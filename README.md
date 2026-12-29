# Article Factory

A Claude skill that researches keywords and writes complete SEO articles with an FAQ, metadata and images, ready to paste into WordPress. It works for any website.

## Install

**Claude app or claude.ai:** download [`article-factory.zip`](article-factory.zip) and upload it as a skill in Claude's settings.

**Claude Code, as a plugin:** replace `OWNER/REPO` with this repository.

```
/plugin marketplace add OWNER/REPO
/plugin install article-factory@article-factory
```

**Claude Code, as a plain skill:** copy `skills/article-factory` into `~/.claude/skills/`.

## Use

Run the Article Factory command, or ask Claude to use Article Factory. An app opens beside the chat. Choose what to make, add your website link and press Start. Where the app cannot be opened, the same steps run in the chat.

## How articles are written

Each article is researched, planned, written and then edited in a separate pass, following `references/writing.md`. Then the SEO checks run. If the research or editing cannot be finished, the article is still made and **To check** says so.

## Fix an existing article

Choose **Fix an article** and paste it in. The app reads it, shows what could be better and lists the parts it found, such as the title, headings, examples, links, FAQ and metadata. Tick anything that must stay exactly as it is, then choose:

- **Fix my article:** improves the writing, structure and SEO, and writes the metadata
- **Generate optimized metadata:** writes the metadata and leaves the article alone

Both let you customise the metadata first. After a fix, **Changes** shows the text before and after. 

Tick **Update old facts** to have a fix search the web first. It corrects old figures, dates and rules, and fills thin sections. The **Facts** tab lists each one with its source, so you can open it before publishing. An old fact inside a part you kept is left alone and listed under **To check**. Without this option, a fix adds no new facts.

Videos and embeds cannot be read, so add them again in WordPress.

## SEO checks

Articles are written and checked using targets based on Yoast SEO's guidance, including:

- how often the keyphrase appears, and where: introduction, headings, SEO title, meta description and slug
- meta description length
- sentence, paragraph and section length
- passive voice and transition words

It fixes what it can and lists the counted checks that still fail under **To check**. You don't need Yoast to use the skill. If you do use it, the results won't match its score exactly. This project is not affiliated with or endorsed by Yoast.

## Metadata settings

Press **Metadata settings** in the app to change how each field is written: length, website name, keyphrase, instructions, a fixed value, or whether to include it at all. By default the SEO title is 55 to 60 characters with the website's name counted.

Changes save by themselves and carry over to the next run. Reset one field, or press **Reset everything to default**.

## Please check before publishing

Article Factory uses AI, so it won't get everything 100% right. Facts, figures, links, keyword ideas, SEO checks and images can all contain mistakes. Read the whole article and go through **To check** before you publish. It does not guarantee rankings or traffic, and it never publishes anything for you.

## Optional setup

- **Google Sheets:** connect it in Claude's connector settings, under the name "Google Sheets", to avoid repeated keywords and save new ones.
- **Claude in Chrome:** used in the chat version to estimate search volume from Google Trends.
- **WordPress categories:** list your website's categories in `skills/article-factory/references/categories.md`, replacing the `example.com` sample. Without a list, Claude uses the closest match from your blog. If you install from the zip, edit the file inside it before uploading.

The skill comes with no website, sheet link or account details, and does not save the ones you enter during setup. It keeps only the keywords already written about, your finished articles, and any metadata settings you change, including a website name if you type one there.

## Licence

[MIT](LICENSE), except the third-party code below.

## Third-party code

`app/purify.min.js` is DOMPurify (Apache 2.0 or MPL 2.0) and `app/motion.min.js` is Motion (MIT). Their notices are in the files.
