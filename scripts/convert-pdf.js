const { mkdir, mkdtemp, readFile, rm, writeFile } = require('node:fs/promises');
const { tmpdir } = require('node:os');
const path = require('node:path');
const { pathToFileURL, fileURLToPath } = require('node:url');
const MarkdownIt = require('markdown-it');
const { chromium } = require('playwright');
const config = require('../docsifytopdf');

const root = path.resolve(__dirname, '..');
const markdown = new MarkdownIt();

function visit(tokens, callback) {
	for (const token of tokens) {
		callback(token);
		if (token.children) {
			visit(token.children, callback);
		}
	}
}

async function convert() {
	const chapters = [];
	for (const contents of config.contents) {
		const sidebar = path.resolve(root, contents);
		visit(markdown.parse(await readFile(sidebar, 'utf8'), {}), token => {
			if (token.type !== 'link_open') {
				return;
			}
			const target = new URL(token.attrGet('href'), pathToFileURL(sidebar));
			if (target.protocol === 'file:' && target.pathname.endsWith('.md')) {
				target.search = '';
				target.hash = '';
				const chapter = fileURLToPath(target);
				if (!chapters.includes(chapter)) {
					chapters.push(chapter);
				}
			}
		});
	}
	if (!chapters.length) {
		throw new Error('No Markdown chapters found in the configured contents.');
	}

	const sections = [];
	for (const chapter of chapters) {
		const tokens = markdown.parse(await readFile(chapter, 'utf8'), {});
		visit(tokens, token => {
			for (const attribute of ['src', 'href']) {
				const value = token.attrGet(attribute);
				if (value && !value.startsWith('#')) {
					const base = attribute === 'href'
						? new URL(
							path.relative(root, chapter).split(path.sep).map(encodeURIComponent).join('/'),
							'https://github.com/microsoft/generative-ai-for-beginners/blob/main/')
						: pathToFileURL(chapter);
					token.attrSet(attribute, new URL(value, base).href);
				}
			}
		});
		sections.push(`<section>${markdown.renderer.render(tokens, markdown.options, {})}</section>`);
	}

	const temporary = await mkdtemp(path.join(tmpdir(), 'genai-pdf-'));
	let browser;
	try {
		const html = path.join(temporary, 'curriculum.html');
		await writeFile(html, `<!doctype html><html lang="en"><head><meta charset="utf-8">
<title>Generative AI for Beginners</title><style>
body { font: 12px/1.6 sans-serif; overflow-wrap: anywhere; }
img { max-width: 100%; } pre { white-space: pre-wrap; }
table { border-collapse: collapse; } td, th { border: 1px solid #ccc; padding: 6px; }
section + section { break-before: page; } h1, h2, h3 { break-after: avoid; }
</style></head><body>${sections.join('\n')}</body></html>`);
		browser = await chromium.launch();
		const page = await browser.newPage({ javaScriptEnabled: false });
		await page.goto(pathToFileURL(html).href, { waitUntil: 'load' });
		const brokenImages = await page.locator('img').evaluateAll(images =>
			images.filter(image => !image.complete || image.naturalWidth === 0).map(image => image.src));
		if (brokenImages.length) {
			throw new Error(`Could not load PDF images: ${brokenImages.join(', ')}`);
		}
		await page.emulateMedia({ media: config.emulateMedia });
		const output = path.resolve(root, config.pathToPublic);
		await mkdir(path.dirname(output), { recursive: true });
		await page.pdf({ ...config.pdfOptions, path: output });
		console.log(`PDF written to ${output} (${chapters.length} chapters)`);
	} finally {
		try {
			if (browser) {
				await browser.close();
			}
		} finally {
			await rm(temporary, { recursive: true, force: true });
		}
	}
}

convert().catch(error => {
	console.error(error);
	process.exitCode = 1;
});
