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

## Optional setup

- **Google Sheets:** connect it in Claude's connector settings, under the name "Google Sheets", to avoid repeated keywords and save new ones.
- **Claude in Chrome:** used in the chat version to estimate search volume from Google Trends.
- **WordPress categories:** list your website's categories in `skills/article-factory/references/categories.md`, replacing the `example.com` sample. Without a list, Claude uses the closest match from your blog. If you install from the zip, edit the file inside it before uploading.

The skill comes with no website, sheet link or account details, and does not save the ones you enter.

## Licence

[MIT](LICENSE), except the third-party code below.

## Third-party code

`app/purify.min.js` is DOMPurify (Apache 2.0 or MPL 2.0) and `app/motion.min.js` is Motion (MIT). Their notices are in the files.
