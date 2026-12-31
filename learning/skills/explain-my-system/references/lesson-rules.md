# Lesson rules

The picture shows their system, and each step changes one thing in it.

## Layout

[assets/lesson.html](../assets/lesson.html) has every part below. Keep the parts and replace the content.

1. **Header:** a short path such as "Server access / Lesson 1 of 1", the title, one line on what they'll follow, and chips for minutes, level and number of steps.
2. **Picture panel:** the largest thing on the page, visible without scrolling on a computer.
   - Across the top, four status cards with the numbers or states the lesson changes, such as "Port 22 open to: whole internet". Each card shows a red, green or grey dot with its label.
   - Beside them, Replay and Pause buttons.
   - Under the picture, a one-line key for its colors.
3. **Step panel**, to the right of the picture, or under it on a phone:
   - the step number;
   - a tag: Problem, Idea, Fix, Risk, Case or Choice;
   - the step title;
   - two short paragraphs;
   - a box with one sentence: "Key idea", or "Watch out" for risks;
   - Back and Next buttons. Next names the following step.
4. **You'll learn:** five or six checkboxes that tick themselves as they reach the step that teaches each one.
5. **In this lesson:** a row of numbered steps along the bottom. They can click any step to jump to it.

## The steps

- Start with how it works today, then the problem, then what would fix it, then the cases that test the fix: a lost device, an outage, a mistake. End with the options and a recap.
- In each step, change one thing in the picture: a part appears, a path is blocked, or a label changes. Update the status cards to match.
- Show commands they would type in `code`, with placeholders for addresses and names.
- Where they have to choose, show the options side by side, mark the one you recommend, and give its cost in one line.

## Look

The page looks like a tabletop model of their system on an engineering grid.

- **Ground:** warm off-white with a faint isometric grid, and a matching dark version for dark mode.
- **Lettering:** a monospace font computers already have, for everything. Titles are heavy and at least twice the size of the reading text, which is 16px or more.
- **Parts:** 3D blocks lit from the top left.
  - Each block has a light top, a mid-tone left side, a darker right side, a lit top edge and a shadow on the floor.
  - Color each block by its role:
    - **blue:** servers;
    - **cream:** devices and the internet;
    - **orange:** walls and firewalls;
    - **red:** attackers or failures;
    - **green:** spare ways in;
    - **purple:** private networks.
  - Group parts that live together, such as one data center, on a raised base.
- **Labels:** pill-shaped tags with a dark outline and a hard shadow underneath, placed on or beside the part they name.
- **Paths:** colored lines with dashes. They only move to show something flowing, and they stop when the person presses Pause or their system asks for less motion.
- **Panels and buttons:** raised, with a dark bottom edge. Buttons visibly press down. The Next button is green and stands out most.
- **Colors:** each color has one meaning across the page: red only for danger, and green only for safe or the main action.

## Build

- **One file:** put all the styles, code and drawings inside it, and load nothing from the internet. Save it as `<question>.html` where they ask, or in the current folder, without replacing an existing file.
- **Words:** keep all the words in one place in the code, with one entry per step. For two languages, add a switch and remember their choice.
- **Controls:** the arrow keys step back and forward, and the space bar pauses. Every control works with a keyboard and a finger.
- **Phone:** it works at 400px wide with nothing scrolling sideways. The status cards sit two to a row.
- **Checks:** before you hand it over, confirm the page has no secrets, real addresses or user names, unless they asked for them.
