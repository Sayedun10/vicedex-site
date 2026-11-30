# vicedex.org

Static site for Vicedex Properties (wholesale real estate, Camden County NJ + Worcester County MA). Plain HTML, served by GitHub Pages with the custom domain in `CNAME`.

Pages: `/` home, `/camden-nj/`, `/worcester-ma/`, `/how-we-buy/`, `/buyers/`, `/privacy/`.

**Editing:** the HTML pages are generated. Change `_src/build.py` (copy, sections, photo credits), `assets/site.css` (design) or `assets/site.js` (forms), then run `python3 _src/build.py` from the repo root and commit the result. GitHub Pages does not publish the `_src` folder.

**Forms** post to `FORM_ENDPOINT` in `assets/site.js` when set; until then they open a pre-filled email to vicedexinfo@gmail.com.

**Photos** are from Wikimedia Commons under CC licenses, credited on each photo and on `/privacy/#credits`.

**Compliance copy to keep:** wholesale/assignment disclosure, no foreclosure targeting in NJ, MA outright purchases only (no leasebacks, buy-back options or upfront fees), SMS consent wording on seller forms.
