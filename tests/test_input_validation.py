"""Tests for shared.python.input_validation."""

import pytest

from shared.python.input_validation import (
    sanitize_prompt_input,
    validate_email,
    validate_number_input,
    validate_text_input,
    validate_url,
)


class TestValidateNumberInput:
    def test_valid_number(self):
        assert validate_number_input("5", min_val=1, max_val=20) == 5

    def test_strips_whitespace(self):
        assert validate_number_input("  7  ") == 7

    def test_below_minimum_raises(self):
        with pytest.raises(ValueError, match="between"):
            validate_number_input("0", min_val=1, max_val=20)

    def test_above_maximum_raises(self):
        with pytest.raises(ValueError, match="between"):
            validate_number_input("21", min_val=1, max_val=20)

    def test_non_numeric_raises(self):
        with pytest.raises(ValueError):
            validate_number_input("abc")


class TestValidateTextInput:
    def test_valid_text(self):
        assert validate_text_input("Hello World", max_length=100) == "Hello World"

    def test_trims_result(self):
        assert validate_text_input("  padded  ") == "padded"

    def test_empty_not_allowed_raises(self):
        with pytest.raises(ValueError, match="empty"):
            validate_text_input("   ")

    def test_empty_allowed_returns_empty(self):
        assert validate_text_input("   ", allow_empty=True) == ""

    def test_too_long_raises(self):
        with pytest.raises(ValueError, match="too long"):
            validate_text_input("x" * 11, max_length=10)

    def test_too_short_raises(self):
        with pytest.raises(ValueError, match="too short"):
            validate_text_input("ab", min_length=5)


class TestSanitizePromptInput:
    def test_plain_text_unchanged(self):
        assert sanitize_prompt_input("Hello, world!") == "Hello, world!"

    def test_removes_template_injection(self):
        result = sanitize_prompt_input("Hello {{system}} world")
        assert "{{" not in result
        assert "}}" not in result

    def test_removes_variable_substitution(self):
        result = sanitize_prompt_input("value ${danger} here")
        assert "${" not in result

    def test_removes_script_tags(self):
        result = sanitize_prompt_input("hi <script>alert(1)</script> there")
        assert "<script" not in result.lower()

    def test_removes_javascript_url(self):
        result = sanitize_prompt_input("click javascript:alert(1)")
        assert "javascript:" not in result.lower()

    @pytest.mark.parametrize(
        "value, strict, expected",
        [
            ("javasjavascript:cript:alert(1)", False, "alert(1)"),
            ("ok {${x}{secret}} ok", False, "ok ok"),
            # The strict filter drops "|", which joins the two halves
            ("java|script:alert(1)", True, "alert(1)"),
        ],
    )
    def test_removes_patterns_joined_by_a_removal(self, value, strict, expected):
        assert sanitize_prompt_input(value, strict=strict) == expected

    def test_empty_returns_empty(self):
        assert sanitize_prompt_input("") == ""

    def test_too_long_raises(self):
        with pytest.raises(ValueError, match="too long"):
            sanitize_prompt_input("x" * 11, max_length=10)

    def test_checks_length_before_removing_patterns(self):
        with pytest.raises(ValueError, match="too long"):
            sanitize_prompt_input("ok" + "{{a}}" * 2, max_length=10)

    def test_only_invalid_characters_raises(self):
        with pytest.raises(ValueError, match="invalid characters"):
            sanitize_prompt_input("{{a}}")

    def test_preserves_newlines(self):
        assert sanitize_prompt_input("line one\nline two") == "line one\nline two"

    def test_preserves_tabs(self):
        assert sanitize_prompt_input("col1\tcol2") == "col1\tcol2"

    def test_collapses_runs_of_spaces(self):
        assert sanitize_prompt_input("a    b") == "a b"

    def test_normalizes_windows_line_endings(self):
        assert sanitize_prompt_input("a\r\nb") == "a\nb"

    def test_strict_mode_removes_angle_brackets(self):
        result = sanitize_prompt_input("<img src=x onerror=alert(1)>", strict=True)
        assert result == "img src=x onerror=alert(1)"

    def test_strict_mode_keeps_the_listed_punctuation(self):
        text = "Hello, world! (ok) a-b: c; d? e=f and/or 50% #1 @me $5 & 'q' \"q\" 2*3+1"
        assert sanitize_prompt_input(text, strict=True) == text


class TestValidateEmail:
    def test_valid_email_lowercased(self):
        assert validate_email("User@Example.COM") == "user@example.com"

    @pytest.mark.parametrize(
        "bad", ["notanemail", "missing@domain", "@nolocal.com", "spaces in@x.com"]
    )
    def test_invalid_email_raises(self, bad):
        with pytest.raises(ValueError):
            validate_email(bad)


class TestValidateUrl:
    @pytest.mark.parametrize("scheme", ["https", "http"])
    @pytest.mark.parametrize("port", ["", ":8443"])
    @pytest.mark.parametrize("suffix", ["?q=test", "#section", "?q=test#section"])
    def test_query_and_fragment_without_path(self, scheme, port, suffix):
        url = f"{scheme}://example.com{port}{suffix}"
        assert validate_url(url, require_https=scheme == "https") == url

    @pytest.mark.parametrize("suffix", ["?q=test", "#section", "?q=test#section"])
    def test_http_query_and_fragment_rejected_when_https_required(self, suffix):
        with pytest.raises(ValueError):
            validate_url(f"http://example.com{suffix}")

    @pytest.mark.parametrize(
        "url",
        [
            "https://example.com?q=two words",
            "https://example.com#two words",
            "https://example.com:65536?q=test",
            "https://example.com:abc#section",
            "https://example.com:٩٩٩?q=test",
        ],
    )
    def test_invalid_query_and_fragment_urls_raise(self, url):
        with pytest.raises(ValueError):
            validate_url(url)

    def test_valid_https(self):
        assert validate_url("https://example.com/path") == "https://example.com/path"

    def test_http_rejected_when_https_required(self):
        with pytest.raises(ValueError):
            validate_url("http://example.com")

    def test_http_allowed_when_not_required(self):
        assert validate_url("http://example.com", require_https=False) == "http://example.com"

    def test_garbage_raises(self):
        with pytest.raises(ValueError):
            validate_url("not a url")

    def test_https_url_with_port(self):
        assert validate_url("https://internal:8443/health") == "https://internal:8443/health"

    def test_local_model_server_with_port(self):
        assert (
            validate_url("http://localhost:11434/api/generate", require_https=False)
            == "http://localhost:11434/api/generate"
        )

    def test_ip_with_port(self):
        assert validate_url("http://127.0.0.1:1234/v1", require_https=False) == (
            "http://127.0.0.1:1234/v1"
        )

    def test_out_of_range_port_raises(self):
        with pytest.raises(ValueError):
            validate_url("https://internal:65536/health")
        with pytest.raises(ValueError):
            validate_url("http://localhost:99999/v1", require_https=False)

    def test_non_ascii_digit_port_raises(self):
        # A port made of Arabic-Indic digits must not pass; only ASCII digits are valid.
        with pytest.raises(ValueError):
            validate_url("http://localhost:٩٩٩/v1", require_https=False)
