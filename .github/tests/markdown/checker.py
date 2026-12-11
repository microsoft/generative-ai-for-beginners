"""Keep normal Markdown checks, exempting generated translation paths from tracking."""

from pathlib import Path

from markdown_checker import Config, MarkdownPath, main
from markdown_checker.checks import REGISTRY
from markdown_checker.checks.tracking import PathsTrackingCheck
from markdown_checker.utils.extract_links import MarkdownLinks
from markdown_checker.utils.url_pipeline import URLCheckService


class CoursePathsTrackingCheck(PathsTrackingCheck):
    def __init__(self, translations_dir: Path):
        self.translations_dir = translations_dir.resolve()

    def run(
        self,
        links: MarkdownLinks,
        config: Config | None = None,
        service: URLCheckService | None = None,
    ) -> list[MarkdownPath]:
        return [
            issue
            for issue in super().run(links, config, service)
            if not Path(issue.get_full_path_relative())
            .resolve()
            .is_relative_to(self.translations_dir)
        ]


if __name__ == "__main__":
    translations = Path(__file__).resolve().parents[3] / "translations"
    REGISTRY[PathsTrackingCheck.name] = CoursePathsTrackingCheck(translations)
    main()
