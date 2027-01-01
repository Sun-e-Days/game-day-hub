# Game Day Hub

An editable single-page NBA and NHL scoreboard snapshot. Open `index.html` in a browser to run it. The source contains the HTML, CSS, JavaScript and snapshot data; no build step is required.

## Tracker concepts

Open `tracker-examples/index.html` to compare three interactive sports-tracker layouts: War Room, Slip Theater, and Arena Pulse. The page presents them as options, says what each layout is good for, and lets two people switch or compare without picking a winner. NBA and NHL tickets use the Dec 29–30 snapshot. NFL uses a labeled sample slate because that snapshot has no NFL games. A skippable walkthrough covers what to check before the game and what to watch once games are on. Best legs to build from ranks open sample legs from the stats on the board. The board has no sportsbook odds, and the ranking is not betting advice. These tickets are demo tracking data, not betting advice. Scores still come from the static snapshot and the sample NFL slate; the demo clock only animates sample legs.

## Android app

The `android/` project packages the tracker as an installable app named Game Day Tracker. Open `android/README.md` for the build steps. The app loads the tracker offline from the packaged page.

## Working with your AI

Connect this private repository to your coding AI, or clone/download the repository and open the files in your AI workspace. Ask it to inspect the existing source, implement requested changes, and preserve features and mobile layout. Test changes locally, then commit to a branch and open a pull request so both collaborators can review and merge. Pull the latest main branch before starting new work.

## Data

The included scores and related game details are a static snapshot, not a live feed. If you add live data, use an authorized provider and clearly label update times, stale data and errors. Never commit API keys or passwords.

## Suggested AI prompt

Read the repository before editing. Keep the existing working design and functionality unless I explicitly request a change. Make small, testable edits, verify mobile and desktop layouts, and summarize changed files and limitations. Do not commit secrets. Work on a new branch and submit a pull request for review.
