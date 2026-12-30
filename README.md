# Editorial

A Claude skill that researches keywords and writes complete SEO articles with an FAQ, metadata and images, ready to paste into WordPress. It works for any website.

## Install

**Claude app or claude.ai:** download [`editorial.zip`](editorial.zip) and upload it as a skill in Claude's settings.

**Claude Code, as a plugin:** replace `OWNER/REPO` with this repository.

```
/plugin marketplace add OWNER/REPO
/plugin install editorial@editorial
```

**Claude Code, as a plain skill:** copy `skills/editorial` into `~/.claude/skills/`.

## Use

Run the Editorial command, or ask Claude to use Editorial. An app opens beside the chat. Choose what to make, add your website link and press Start. Where the app cannot be opened, the same steps run in the chat.

## How articles are written

Each article is researched, planned, written and then edited in a separate pass, following `references/writing.md`. Then the SEO checks run. If the research or editing cannot be finished, the article is still made and **To check** says so.

## Write in your own style

Press **Settings > Writing style** and reference the article you are most proud of. Editorial works out how you write and follows it in new articles. You can add up to 3 articles.

It learns:

- **How you write:** voice, tone, rhythm, introductions and endings
- **How you lay out an article:** length, number of sections, paragraph length, lists, tables
- **How you format:** heading capitals, questions or statements, numbers as words or digits, British or American spelling
- **How you write metadata:** paste the SEO title, meta description and excerpt with the article, and new ones follow their wording and length

You see everything it learned and can change any of it. Switch between **Like yours** and **Standard** at any time, or remove it.

Your style replaces the standard writing targets, so the SEO checks no longer ask for question headings, Title Case or 6 to 7 sections if you don't write that way. Facts, risk wording, keyphrase placement, indirect internal links and the metadata maximums stay as they are. Metadata settings you changed yourself come before the style. A text under 400 words, or without at least 2 sections, teaches the voice but not the layout.

The articles you paste are not kept. The style notes and up to 4 short passages are, and they carry over to new copies of the app. A new article is checked so that it does not repeat whole sentences from those passages.

## Estimated SV and KD

Every suggested keyword shows an estimated search volume (SV) and keyword difficulty (KD), such as "Est. SV 1k-5k" and "Est. KD 20-40". If you set a target, the ones estimated to meet it come first.

These are only estimates made by Claude, not figures from Ahrefs or Semrush, and they can be wrong. Double-check them in Ahrefs, Semrush or any tool of your choice before you decide.

A new Keyword Ideas tab has a Projected KD column. In a tab you already have, add a column with that name if you want KD saved too.

## Use Search Console data

Choose **Use my Search Console data** and add the zip from **Performance > Search results > Export > Download CSV**. The app sorts your searches into themes. Each theme can have several blogs, such as "What is X" and "X vs Y", and each blog gets its own content intent, main keyword and other target keywords. No keyword is given to two blogs. When one is written, it is told to leave the other blogs' keywords alone.

It then searches your website for each blog and says what to do:

- **Write a new article:** you show up in Google, but no page with that intent was found
- **Improve the page you have:** one page already serves that intent, so a second article would compete
- **Pages that may compete:** 2 or more pages serve it, with a suggested main page if the data shows one

Searches in the top 3 and ones with your brand name are left out. The standard export does not say which page ranks for which search. A table with both a query and a page column, such as one from Looker Studio, finds competing pages more reliably. The check cannot see pages that Google has not indexed. The export stays in that copy of the app until you press **Clear** or replace it.

## Fix an existing article

Choose **Fix an article** and paste it in. The app reads it, shows what could be better and lists the parts it found, such as the title, headings, examples, links, FAQ and metadata. Tick anything that must stay exactly as it is, then choose:

- **Fix my article:** improves the writing, structure and SEO, and writes the metadata
- **Generate optimized metadata:** writes the metadata and leaves the article alone

Both let you customise the metadata first. After a fix, **Changes** shows the text before and after. 

Paste what you see in Google's search suggestions and "People also ask" into **What people search on Google**, and the ones that fit shape the headings. The same box is there for **Write with my keyword**.

Tick **Update old facts** to have a fix search the web first. It corrects old figures, dates and rules, and fills thin sections. The **Facts** tab lists each one with its source, so you can open it before publishing. An old fact inside a part you kept is left alone and listed under **To check**. Without this option, a fix adds no new facts.

Videos and embeds cannot be read, so add them again in WordPress.

## SEO checks

Articles are written and checked using targets based on Yoast SEO's guidance, including:

- how often the keyphrase appears, and where: introduction, headings, SEO title, meta description and slug
- meta description length, 145 to 158 characters by default
- question H2s, and the keyphrase or a synonym in at least half of the H2s
- numbers written as digits throughout
- sentence and section length, and full paragraphs instead of a string of short ones
- a conclusion written in paragraphs, never bullet points or numbering
- a meta description that says what the article covers and does not repeat the title's phrase
- internal links placed on natural words in a sentence, never "read more", "see our guide" or "our academy explains", and no hard selling
- transition words in about 30% of sentences, never forced in, and passive voice

Before you see the article, a **Final check** reads every rule against it once more and counts the metadata again. The maximum lengths in your settings are never passed: a field that is over is rewritten, and shortened by the app if no rewrite fits.

It fixes what it can and lists the counted checks that still fail under **To check**. You don't need Yoast to use the skill. If you do use it, the results won't match its score exactly. This project is not affiliated with or endorsed by Yoast.

## How it checks for competing pages

- **Your business:** the app first reads your website to learn your industry, and keeps keywords and topics to it. Pasted Google questions about another subject are left out and listed.
- **Your website:** each keyword gets its own `site:` search. "No page" counts only if the search showed at least one page from your website. Otherwise it says the website could not be checked. Pages listed in your Search Console export are compared too, and a page counts only if a search or the export really showed it.
- **Articles written together:** keywords with the same intent are never given to two articles without asking you. Each finished article is then checked for the others' keywords in its title, headings, FAQ questions and metadata, and reworded if needed.

The search runs through Claude, not Google itself, so confirm important ones with the Google link beside each keyword.

## Several articles in one go

Choose 1 to 5 under **How many articles?** The app picks a keyword with a different intent for each, or you type them yourself: each article has its own card, with one box for each keyword and an **Add keyword** button. A pasted list is split into boxes. In a keyword list or Search Console plan, tick **Select** on the ones you want, then press **Write articles**.

Every article is planned first, so any questions come at the start. Then they are written one after the other, and each is told which keywords belong to the others. If two would compete, the app asks whether to combine them. If one fails, the rest carry on. If you stop, it carries on from the last finished step.

More articles take longer and use more of your Claude limit.

## More than one keyword for an article

Choose how many keywords one article should target: 1, 3, 5 or 10. The app researches the extra ones. It keeps only those with the same intent that your website has no page about. With **Let me pick**, a table shows each one with its website check, SV and KD, and you can untick any before it writes. If you already have them, press **Add keyword** and type each one in its own box. The app finds the rest.

## Choose what to include

Before a run, **What to include** lists every part: images, FAQ, metadata, internal links, research, the editing pass and the final check. Everything is on. Untick what you do not need. Fewer parts finish sooner. Images can still be made later with **Make the images**.

## Use your own topic

With **Let me pick**, type your own topic under the suggested ones. The app polishes the title if needed and runs the same website check. If nothing competes, it is used. If something does, the app shows which pages and lets you use it anyway.

## Covers in Canva

The cover is an SVG made to Canva's upload rules: SVG 1.1, 200 px wide, with solid colours and no gradients, filters or CSS. It stays sharp at any size. A cover with words is a PNG, because Canva wants text turned into shapes.

## Image settings

The app asks once about your cover overlay, text on the cover, text or labels on the inside images, style, colours, colour codes and sizes. It then uses the same answers for every article, in new copies of the app too. Change them under **Settings > Image settings**, or in the **Images** tab.

When there is text on an image, the app checks that every word is there, inside the frame, large enough and not overlapping. It redraws once if not. Still look at each image before you publish.

Claude plans an idea for each image, draws it as flat editorial vector art, then looks at the finished picture once and corrects what is wrong. These are illustrations, not photos. For a photo, copy the prompt into an image generator.

**Redo** starts from a new idea, so the whole picture changes. The old one stays until the new one is ready. To keep a picture and change one thing, press **Edit** and describe it.

## Internal links

Press **Settings** and choose **Add internal links** or **No internal links**. With none, new articles have no links at all, not even to the product page, and the app removes any that slip in. The choice is kept for every article and for new copies of the app.

When you fix an article with this setting on **No internal links**, its links are taken out and listed under **To check**. Tick **Links** to keep them. Any other part you keep stays word for word, links included.

## Going back and carrying on

Leaving while an article is being made asks first. **Pick up where you left off** on the first screens opens your last article, keyword list or Search Console plan, or carries on a stopped article from its last finished step. It also works after a reload. **Clear** removes it.

## Edit one part

Every part of a finished article has its own **Edit** button: the title, each section, each FAQ question, each metadata field, each image and its alt text.

- **Describe it:** write exactly what should change and press **Apply change**. Your request comes before the style rules.
- **Type it myself:** change the words directly. Images can only be described.

In a section, click one paragraph, heading, list or table to change only that. Nothing outside the part you chose is touched. **What changed** shows the text before and after, and **Undo this change** puts the last text change back. Metadata still cannot go over the maximum in your settings.

To change several things at once, ask under **What next?**.

## Metadata settings

Press **Settings** in the app to change how each field is written: length, website name, keyphrase, instructions, a fixed value, or whether to include it at all. By default the SEO title is 55 to 60 characters with the website's name counted, as in "Title | Website Name". You can switch the sign to a dash.

Tables are copied at full width, because many WordPress themes shrink them. If your theme or editor removes that, set the table to full width in WordPress.

Changes save by themselves and carry over to the next run. Reset one field, or press **Reset everything to default**.

## Please check before publishing

Editorial uses AI, so it won't get everything 100% right. Facts, figures, links, keyword ideas, SEO checks and images can all contain mistakes. Read the whole article and go through **To check** before you publish. It does not guarantee rankings or traffic, and it never publishes anything for you.

## Optional setup

- **Google Sheets:** connect it in Claude's connector settings, under the name "Google Sheets", to avoid repeated keywords and save new ones.
- **Claude in Chrome:** used in the chat version to estimate search volume from Google Trends.
- **WordPress categories:** list your website's categories in `skills/editorial/references/categories.md`, replacing the `example.com` sample. Without a list, Claude uses the closest match from your blog. If you install from the zip, edit the file inside it before uploading.

The skill comes with no website, sheet link or account details, and never carries the ones you enter over to a new copy. Each copy keeps your current work in its own private storage, including the website you entered but not the sheet link, so you can pick it up again. Press **Clear** to remove it. New copies start with only the keywords already written about, your image settings, your internal link setting, your writing style and any metadata settings you change, including a website name if you type one there.

## Licence

[MIT](LICENSE), except the third-party code below.

## Third-party code

`app/purify.min.js` is DOMPurify (Apache 2.0 or MPL 2.0) and `app/motion.min.js` is Motion (MIT). Their notices are in the files. `app/selawik-400.woff2` and `app/selawik-600.woff2` are Selawik, Microsoft's open font (SIL Open Font License 1.1, in `app/selawik-LICENSE.txt`).
