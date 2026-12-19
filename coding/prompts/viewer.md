## How to read the papers (cloud browser + Google Docs viewer)
These are PLATEAU papers on KiltHub (figshare). Shell downloads are blocked.
1. Get the PDF file id: WebFetch https://api.figshare.com/v2/articles/<article id> and ask for every file's
   name and id. Use the PDF file (if several, the paper PDF, not slides).
2. Open it in the cloud browser (mcp__remote-browser__* tools; call browser_open_window with no
   arguments first, use the ids it returns): navigate to
   https://docs.google.com/viewer?url=https%3A%2F%2Fndownloader.figshare.com%2Ffiles%2F<file id>
   The viewer shows "Page 1 of N" (N = page count) and the snapshot contains each loaded page's text
   under headings "Page k of N". Pages load lazily: to read further pages, type a page number into the
   page textbox (ref shown in the snapshot, label "Page is 1") and press Enter, or press End/PageDown,
   then take browser_snapshot again (you can pass find="Page 7 of" to cut the output).
   Note: page 1 may be a KiltHub/PLATEAU cover sheet; per the manual, do not count an archive cover page
   in F5/F6 (report it in notes). Page numbers in evidence = PDF page order.
3. Do not sign in anywhere, press nothing but viewer navigation, do not open other sites.
When done, close nothing (another coder uses the same browser after you).
