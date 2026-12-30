# Images

Make the image files, ready to upload to WordPress, each with its placement and alt text.

## What is needed

Use the article, focus keyphrase and brand already in the chat. Work out the keyphrase and brand from the article where possible. Ask only for what is missing, in one text box, such as "Paste your article or its link". If a link does not open, ask for the article text.

If the user asks for only one image, or a redo of one, give only that one. If they left images out, make none and skip the cover box.

## Cover box

Show these questions together, before making any image. In a full run they were already answered in setup.

1. Clickable: "Where does your cover overlay (logo and title) go?"
   - No overlay
   - Left side
   - Right side
   - Bottom
2. Clickable: "Text on the cover?" Only when there is no overlay
   - No text
   - Article title
   - Short headline: 2 to 6 words
3. Clickable: "Text on the inside images?"
   - No text
   - Short labels: 2 to 5 labels that name parts of the picture
   - Labels and a heading
4. Clickable: "Image style?"
   - Illustration
   - Infographic
   - Simple icons
5. Clickable: "Brand colours?"
   - Use my website's colours
   - Dark background
   - Light background
6. Clickable: "Image sizes?"
   - Standard: cover 393 x 179 px, inside 638 x 410 px
   - Large: cover 1200 x 630 px, inside 1200 x 800 px

Where one box holds 4 questions at most, use 2 boxes. The user can type another position, colours or size. If they attach their overlay or an example cover, take the position and colours from it. If they skip a question, use no overlay, no text, illustrations, the website's colours and the standard sizes.

Never assume a layout or colours from another brand. Skip the box if the chat already gives the answers for this brand. Ask once, then use the same answers for every image and article until the user changes them. The app keeps them for every later article.

## The images

Make 3 images: 1 cover and 2 inside the article. They look like one set. For each, give:

- **Placement:** the cover is the featured image. For the others, name the exact H2 or H3 and quote the first few words of the paragraph the image goes under. Choose places where a picture helps explain the text, spread through the article. Never draw a made-up screenshot of the product.
- **Size:** as answered in the cover box, each under 100 KB.
- **Prompt:** used to make the image, and given to the user so they can remake it elsewhere. It covers subject, setting, style, colours, composition and shape. Follow the answers on text: give the exact words, or ask for no text. Ask for no logos, brand names or real people, and nothing that suggests guaranteed profit.
- **Cover layout:** follow the overlay answer.
  - **With an overlay:** the cover is a background picture that goes behind the user's own overlay. The prompt must ask for the picture only, never the overlay, logo, title, banner or a space marked for text. Keep the part the overlay covers plain, uncluttered and in a tone the overlay text can be read on, fading smoothly into the subject. Put one clear subject related to the topic entirely in the free part, away from the edges.
  - **No overlay:** use the full frame, with one clear subject.
  - Either way, state the shape that matches the cover size, use the brand colours, and keep the subject simple enough to recognise at that size.
- **Text on images:** only the words agreed in the answers, spelled correctly, in the article's language, and true to the article. Large enough to read at the final size, in strong contrast, away from the edges, never overlapping and never over the subject. Labels sit beside the part they name. Never put text on a cover that has an overlay.
- **Inside images:** no overlay. Use the full frame, in the shape that matches their size, for whatever best explains the text.
- **Alt text:** describes the image and is different each time. Exactly one image, the cover, uses this instead: [Keyphrase] - [Brand name], for example "Running Shoes - Brand Name".

## Choose the idea

The picture should look like a bold editorial illustration: one strong idea, large shapes, few colours, understood in a second. Before writing a prompt, think of 3 ideas, drop the most obvious one, and pick the one that says something about this article and no other.

- **Show what the article is about,** not its field. For weekend gap risk, that is a price chart broken in two by a dark weekend, not a generic chart. Say the article's point in one sentence, then draw that sentence.
- **One main subject,** half to two thirds of the frame high, with 2 to 4 supporting things that tell the rest. More than that turns to clutter at small sizes.
- **Choose what draws well:** charts, screens, documents, buildings, streets, roads, bridges, doors, windows, weather, water, hills, tools, vehicles, clocks and calendars inside a setting. Avoid faces, hands, crowds and animals. If a person is needed, use one small simple figure seen from behind.
- **Give it contrast:** calm against broken, day against night, before against after, big against small.
- **Stay in the reader's world.** Use things that belong to this business and its customers. A comparison from another world, such as cooking for a finance article, confuses people.
- **Avoid the stock picture of the field,** such as a light bulb, a handshake, a target, a rocket, floating coins or a stack of icons.
- **Vary it.** The images of one article share the colours and style, but differ in subject, layout and scale.
- **A redo is a new idea.** Never send the same prompt again. Change the subject, the place and the layout.

The prompt names the main subject and what is happening to it, the 2 to 4 supporting things, where each one sits as a share of the frame, which side the light comes from, 5 or 6 colours as hex codes with what each is for, and the mood.

## Draw it well

For pictures drawn with code. The style is flat editorial illustration: clean shapes, solid colours, confident composition. Never imitate a photo or a painting. Work on a canvas at least 1,200 units wide, even if the file is shown smaller. 5,000 to 9,000 characters is right: careful shapes matter, not the number of them.

**Only solid colours and plain shapes.** Use `path`, `rect`, `circle`, `ellipse`, `polygon`, `line`, `polyline` and `g`, with colours as hex codes in plain attributes. Never use gradients, filters, blur, grain, masks, patterns, `<use>`, `<style>`, `style=""` or embedded images. Canva calls an SVG with them corrupted.

1. **Plan the frame first.** Decide the horizon or base line, the box the main subject fills and the empty area that lets it stand out. Put the subject off centre unless symmetry is the idea. Every object stands on something or is clearly meant to float.
2. **Background in 3 to 5 flat bands or large shapes** of close tones, such as a sky in steps, a low sun as one big circle, or hills in layers. It fills the whole frame and stays quieter than the subject. No tiny details in it.
3. **Build the subject from 15 to 40 clean shapes** in correct proportion. Start from its outline, then add the parts that make it recognisable. Use smooth curves with few points, the same corner radius on like things, and repeats at even steps.
4. **Light and shade as flat shapes.** Pick one light side. Give each main form 3 tones: light, middle and dark. Draw the shade as a hard-edged shape inside the form, and a flat shadow on the ground away from the light.
5. **Depth from overlap and tone.** Near things are larger and stronger, far ones smaller and closer to the background colour. Let one large, dark, simple shape run off an edge at the front if the frame feels empty.
6. **5 or 6 colours, plus lighter and darker tones of them.** The brand colours lead. Use one accent, on the thing that matters most and almost nowhere else. The subject must stand out from the background if the picture were grey.
7. **Lines:** one or two widths, never thinner than 3 units in 1,200, with round ends.
8. **Charts must be right:** candles share one time step and one body width, each wick passes through its body, each candle opens near the last close unless the point is a gap, and sizes vary naturally. Rising and falling candles use two clearly different colours. Grid lines are few and faint.
9. **Leave things out.** No scattered dots, sparkles, floating rings or lines that mean nothing.

By style:
- **Illustration:** a scene, as above.
- **Infographic:** a clear structure of 2 to 5 parts of equal size with one reading direction. Each part shows one step with one simple drawing, on the same base line.
- **Simple icons:** 1 to 3 large objects in one family, with the same corner radius, line width and light side, on a calm background with 1 large shape behind them.

Before finishing, check the numbers: nothing important leaves the frame, parts that should touch do, and nothing covers the subject. Then look at the picture at its real size if you can, and correct only what is wrong.

## Make the files

1. If the app has an image generator, use it with the prompt.
2. If not, draw the image with code, such as HTML or SVG turned into a picture. Follow **Draw it well**. Add text only as the answers say. Numbers must come from the article.
3. If neither is possible, give the prompt alone and say in **To check** that the pictures still have to be made.

Give the cover as an SVG file, so the user can add their own overlay by hand, such as in Canva. Canva asks for SVG 1.1, 150 to 200 px wide and under 3 MB, with no gradients, textures or CSS and with text turned into shapes, so set `width="200"`, a height in the same proportion and `version="1.1"`, and keep the large `viewBox`. A cover with words on it is a PNG instead. Give the 2 inside images as JPG at the exact size, under 100 KB. If the cover came from an image generator and cannot be a real SVG, give it as PNG and say so. Use another format if the user asks for one: SVG, JPG, PNG or WebP. Name each file after what it shows, lowercase and hyphenated, with the cover named after the slug. Look at every image before sending it, and fix anything cut off, unclear, off-brand or in the way of the overlay. Never copy an existing picture, logo or character.

Never put "for illustration purposes only", "illustrative", "sample", "AI-generated" or any similar disclaimer, caption or watermark on an image, or in its prompt, file name or alt text. Every prompt must also ask for no captions, disclaimers or watermarks.

## Reply format

Send the image files to the user in the chat (in Claude, with `SendUserFile`).

Give each image its own subheading (Cover image, Image 2, Image 3). Under it, put file name, placement, size, alt text and prompt, each with its name in bold on its own line and the value below. Put alt text and prompts each in their own code block so they can be copied.

No introduction or commentary.
