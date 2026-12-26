# Drawing the set

[../assets/stories.html](../assets/stories.html) draws the covers and all the stories from one list of settings. It opens in any browser.

## Color options

Show the same covers three ways, inside circles, on a dark or light background like the person's Instagram:

- **One light color** for every cover.
- **One color per Highlight**, repeated in its stories.
- **One dark color** with light outlines.

Covers look tiny on a phone. If an object disappears into the background, make its outline thicker or change the object.

## Objects

One clear object per Highlight. In order of preference:

1. **Their own photos** of things they really use, cut out from the background.
2. **Generated photos.** Ask for all the objects in one picture to pay only once, then cut them apart. Say the cost first.
3. **Emoji**, which the template uses when no picture is set.

A prompt that works for generated objects:

> A sheet of six separate photographic objects, magazine cut-out style, each on a flat bright green background with wide empty gaps, no shadows, nothing touching, no text. Row 1: [object], [object], [object]. Row 2: [object], [object], [object]. Colors: [their palette]. No green in the objects.

If their palette has green, use a bright blue background instead. Remove the background color, check the edges for a colored rim, and save each object as a transparent PNG.

## Layout

| Area of 1080 x 1920 | What goes there |
|---|---|
| Top 250 px | Nothing. Instagram shows the profile name here |
| 260 to 1330 | Title, object and question, or title and list |
| 1360 to 1650 | Empty, for the poll or link sticker |
| Bottom 250 px | Nothing. The reply bar covers it |

- **Covers:** keep the object in the middle. Instagram crops the picture to a circle.
- **Fonts:** use the ones from their style guide. Check that they include the accents their language needs.
- **Contrast:** dark text on light backgrounds, light text on dark ones. Put a title on a strip of color if it gets lost.
- **Photos:** use only photos they have the right to use. Leave faces and bodies as they are.

## Make the pictures

1. **Edit** the settings at the top of the script in the template.
2. **Open** the page to see everything together, with example stickers. A ⚠️ under a card means its text is too long.
3. **Save** each card as a PNG. Add `#1`, `#2` and so on to the address to show one card at full size, without the example sticker:

   ```
   google-chrome --headless --hide-scrollbars --window-size=1080,1920 --screenshot=hello-1.png "file:///full/path/stories.html#1"
   ```

   If you can't run a browser, give them the page and explain how to take a screenshot of each card.
4. **Check** that each PNG is 1080 x 1920, then look at every one.

Name the files in posting order, such as `1-hello-poll.png` and `2-hello-link.png`.
