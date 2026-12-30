# Images

Make the image files, ready to upload to WordPress, each with its placement and alt text.

## What is needed

Use the article, focus keyphrase and brand already in the chat. Work out the keyphrase and brand from the article where possible. Ask only for what is missing, in one text box, such as "Paste your article or its link". If a link does not open, ask for the article text.

If the user asks for only one image, or a redo of one, give only that one.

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

Make 3 images: 1 cover and 2 inside the article. For each, give:

- **Placement:** the cover is the featured image. For the others, name the exact H2 or H3 and quote the first few words of the paragraph the image goes under. Choose places where a picture helps explain the text, spread through the article. Never draw a made-up screenshot of the product.
- **Size:** as answered in the cover box, each under 100 KB.
- **Prompt:** used to make the image, and given to the user so they can remake it elsewhere. It covers subject, setting, style, colours, composition and shape. Follow the answers on text: give the exact words, or ask for no text. Ask for no logos, brand names or real people, and nothing that suggests guaranteed profit.
- **Cover layout:** follow the overlay answer.
  - **With an overlay:** the cover is a background picture that goes behind the user's own overlay. The prompt must ask for the picture only, never the overlay, logo, title, banner or a space marked for text. Keep the part the overlay covers plain, uncluttered and in a tone the overlay text can be read on, fading smoothly into the subject. Put one clear subject related to the topic entirely in the free part, away from the edges.
  - **No overlay:** use the full frame, with one clear subject.
  - Either way, state the shape that matches the cover size, use the brand colours, and keep the subject simple enough to recognise at that size.
- **Text on images:** only the words agreed in the answers, spelled correctly, in British English, and true to the article. Large enough to read at the final size, in strong contrast, away from the edges, never overlapping and never over the subject. Labels sit beside the part they name. Never put text on a cover that has an overlay.
- **Inside images:** no overlay. Use the full frame, in the shape that matches their size, for whatever best explains the text.
- **Alt text:** describes the image and is different each time. Exactly one image, the cover, uses this instead: [Keyphrase] - [Brand name], for example "Running Shoes - Brand Name".

## Make the files

1. If the app has an image generator, use it with the prompt.
2. If not, draw the image with code, such as HTML or SVG turned into a picture. Make a polished illustration, not a photo: depth, lighting, gradients and one strong subject. Add text only as the answers say. Numbers must come from the article.
3. If neither is possible, give the prompt alone and say in **To check** that the pictures still have to be made.

Give the cover as an SVG file, so the user can add their own overlay by hand, and the 2 inside images as JPG at the exact size, under 100 KB. If the cover came from an image generator and cannot be a real SVG, give it as PNG and say so. Use another format if the user asks for one: SVG, JPG, PNG or WebP. Name each file after what it shows, lowercase and hyphenated, with the cover named after the slug. Look at every image before sending it, and fix anything cut off, unclear, off-brand or in the way of the overlay. Never copy an existing picture, logo or character.

Never put "for illustration purposes only", "illustrative", "sample", "AI-generated" or any similar disclaimer, caption or watermark on an image, or in its prompt, file name or alt text. Every prompt must also ask for no captions, disclaimers or watermarks.

## Reply format

Send the image files to the user in the chat (in Claude, with `SendUserFile`).

Give each image its own subheading (Cover image, Image 2, Image 3). Under it, put file name, placement, size, alt text and prompt, each with its name in bold on its own line and the value below. Put alt text and prompts each in their own code block so they can be copied.

No introduction or commentary.
