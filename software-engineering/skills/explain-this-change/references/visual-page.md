# Visual page

Choose the flow that changed most, such as "a shopper opens a product page". The page shows it as an animated before and after, in one HTML file.

## Steps

1. **Sketch** the flow as 3 to 6 boxes joined by arrows, using everyday names ("Shop server", not `ProductService`). Done when the before and after versions use the same boxes in the same places, so the difference stands out.
2. **Animate** what moves: a request, a file, a payment. Each step moves one thing and shows one short caption. Done when the captions alone tell the story.
3. **Add** the durability and scalability effects as extra scenes, if the change has any. For example, show a restart emptying a box, or a second server appearing. Done when each scene matches a line in the summary.
4. **Build** one file from the rules below. Done when it opens with a double-click and no internet.
5. **Look** at it in a browser, wide and phone-sized, and press every button. If you can't, tell the user it hasn't been viewed. Done when no text overlaps or is cut off.
6. **Hand over** the file's full path and one sentence on what it shows.

## Page layout

1. The one-sentence summary and the advice.
2. The animated diagram, with scene buttons: Before, After, then any extra scenes.
3. The rest of the summary, as short cards.

## Build rules

- **One file:** put the CSS, JavaScript and SVG inside it. Load nothing from the internet.
- **Controls:** Play, Next step and Restart. Wait for the reader to press Play.
- **Reduced motion:** if the reader's system asks for less motion, jump between steps instead of sliding.
- **Color:** use one color for what's new and one for problems, always with a word or icon as well.
- **Text:** at least 16px on the page and in the diagram at its displayed size. Support light and dark mode.
- **Accuracy:** show only what the code does. Label anything you're assuming.
- **Privacy:** leave out passwords, keys and real customer details, even if the change contains them.
- **Location:** save it as `change-explained.html` where the user asks, or in the current folder. Don't commit it unless asked.
