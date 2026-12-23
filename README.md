# nickpettet.com

Personal hub site for Nick Pettet, built as plain HTML/CSS for GitHub Pages.

## Pages
- `index.html`: Home
- `teaching.html`: Teaching, facilitation, and curriculum design experience
- `writing.html`: Writing, including My Story and your latest Substack posts
- `library.html`: Library, your 10/10 books and what you're reading now (from `books.json`)
- `speaking.html`: Talks + booking form
- `work.html`: Career coaching, tutoring, curriculum design, speaking
- `about.html`: About
- `404.html`: Not-found page
- `style.css`: All styling (colors are at the top under `:root`)
- `CNAME`: Tells GitHub Pages to use nickpettet.com

## Before you publish: replace placeholders
Search all files for **REPLACE** and swap in your real details:

| Placeholder | What to put |
|---|---|
| `https://REPLACE-YOUR-SUBSTACK.substack.com` | Your Substack address (used for buttons and the signup embed) |
| `https://www.wyzant.com/REPLACE-YOUR-PROFILE` | Your Wyzant profile link |
| `https://www.linkedin.com/in/REPLACE-YOUR-LINKEDIN` | Your LinkedIn |
| `REPLACE-YOUR-EMAIL@example.com` | Your contact email |
| My Story button on `writing.html` | Optional: link it to your Substack section for these stories |
| `https://formspree.io/f/REPLACE-YOUR-FORM-ID` | Your Formspree form URL (free at formspree.io) for the contact and speaking forms |
| `https://www.goodreads.com/user/show/REPLACE-YOUR-GOODREADS-ID` | Your Goodreads profile link |

Tip: in GitHub's web editor or VS Code, use Find and Replace across files for the Substack link, since it appears on every page.

Optional: add a headshot as `photo.jpg` and uncomment the `<img>` line in `about.html`.

## Publish on GitHub Pages
1. Create a new public repository (for example `nickpettet-site`).
2. Upload every file in this folder to the repository root.
3. Go to **Settings, then Pages**. Under "Build and deployment," choose **Deploy from a branch**, branch `main`, folder `/ (root)`. Save.
4. Under **Custom domain**, enter `nickpettet.com` and save. (The `CNAME` file already contains it.)
5. At Namecheap, go to **Domain List, then Manage, then Advanced DNS** and add:
   - A record, Host `@`, Value `185.199.108.153`
   - A record, Host `@`, Value `185.199.109.153`
   - A record, Host `@`, Value `185.199.110.153`
   - A record, Host `@`, Value `185.199.111.153`
   - CNAME record, Host `www`, Value `YOUR-GITHUB-USERNAME.github.io`

   Remove any old parking-page or URL-redirect records first.
6. After DNS updates (minutes to a few hours), return to **Settings, then Pages** and check **Enforce HTTPS**.

## Library page (books.json)
Edit `books.json` to manage the Library page. It has two lists:
- `reading`: what you're reading now
- `favorites`: your 10/10 books

Each book has `title`, `author`, `category` (shown as a tag, e.g. Philosophy, Fiction), `why` (one sentence), and `link` (Goodreads or Bookshop, or leave it as `""` to hide the button). Keep the commas and quotes as shown; if the page stops loading the books, a missing comma is the usual cause.

## Latest essays on the Writing page (automatic)
The Writing page shows your newest Substack posts, read from `posts.json`. A GitHub Action refreshes that file every 6 hours.

Setup (one time):
1. In `scripts/update_posts.py`, set `SUBSTACK_URL` to your Substack address.
2. In the repo, go to **Settings, then Actions, then General**. Under "Workflow permissions," choose **Read and write permissions** and save.
3. Go to the **Actions** tab, open **Update latest Substack posts**, and click **Run workflow** to fill it the first time.

After that it runs by itself. Until you publish your first post, the page shows "First essays coming soon."

## Editing later
Each page is a normal HTML file. Edit text directly in GitHub (click the file, then the pencil icon) and commit. The site updates in about a minute.
