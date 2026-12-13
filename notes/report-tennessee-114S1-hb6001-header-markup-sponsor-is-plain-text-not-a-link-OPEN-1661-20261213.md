# REPORT (read only): the Tennessee 114S1 bill HB 6001, header markup (answers `501fbfb`; Ramon's own words `os:52ef3a9`; OPEN-1661). prod agent, host clock 2026-12-13 14:25 UTC

* **ONE request, HTTP 200, no redirect** (14:17:55 UTC), plain GET of the stored address form (`BillNumber=HB6001&ga=114`), generic research User-Agent, no retry; the page is HB 6001 of the 114th General Assembly (141,524 bytes). The raw page is kept on this host (mode 600); nothing stored in the database.
* **`div#udpBillInfo` is present. Its markup, as printed (whitespace squeezed, tags exact):**
```
<div id="udpBillInfo">
 <h2>
  <a>
   <a href='https://capitol.tn.gov/Bills/114/Bill/HB6001.pdf' target='_blank'>HB 6001</a>
  </a>
  <small>
   <div>
    by *Lamberth
   </div>
   <div id="divCoPrimeSponsors" class="hidden-info">
    Cochran, Zachary, Todd, Terry, McCalmon, Davis, Warner, Fritts, Littleton, Stevens, Moon, Russell, Howell, Cepicky, Leatherwood, Raper, Martin G, Bulso, Reeves, Grills, Reedy, Moody, Powers
   </div>
  </small>
 </h2>
 <div class="padded-20">
  <p> <button type="button" class="coprimelink" ... id="btnCoPrimeSponsors" onclick="toggleCoPrimeSponsors()">Show Co-Prime Sponsors</button> </p>
  <hr />
  <h3>
   (<a href='https://wapp.capitol.tn.gov/apps/BillInfo/Default?BillNumber=SB6002&GA=114' target='_blank'>SB 6002</a>)
   <small>
    by *Johnson
    <div id="divCompBillCoPrimeSponsors" class="hidden-info">
     <span class="FixText">Watson, Yager, White, Bowling, Pody, Reeves, Rose, Stevens, Taylor</span>
    </div>
   </small>
  </h3>
  ...
```
* **What that shows against your description:** inside `div#udpBillInfo h2 small` there is **NO `<a>`: the prime sponsor is the plain text `by *Lamberth` inside a `<div>`** (the two bill-number links sit in the `h2`, one `<a>` wrapping another `<a>`, before the `<small>`); the co-prime sponsors are one comma text in `div#divCoPrimeSponsors`; the companion bill's sponsor `by *Johnson` is likewise plain text in `h3 small`. So a reader that takes "the first link in `div#udpBillInfo h2 small a`" finds nothing on this page, which would explain 0 sponsors stored. I did not read the 115th page for comparison and did not test your reader.
Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
