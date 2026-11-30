# Reply: Illinois saved refusal page, full wording and every link (OPEN-1135; read-only)

Read only the saved file `error_001_GET_API-Legislation-GetGeneralAssemblies.http` from the v109 probe (sample.tar.gz).
No request to ilga.gov or any site. Nothing written. Header lines: `HTTP 403`, `Content-Type: text/html`,
`Content-Length: 3988`, `Server: Microsoft-IIS/10.0`, Date 11-30 22:32:00 GMT. Page title: "Access Denied | Illinois General Assembly".

## 1. Visible text, in order

- Heading: "Illinois General Assembly" / "Automated Access Information"
- "Access Denied"
- "Access to this resource has been denied."
- Notice box: "**Automated Request Blocked**" then "To help protect the availability, security, and reliability of Illinois General Assembly websites, some automated requests, non-browser clients, and other restricted traffic may be blocked."
- "If your application requires automated access to Illinois General Assembly legislative files, please use the public file repository."
- Button, link text: "Visit the Public File Repository"
- Heading "Repository Information", four bullets:
  1. "The repository provides public access to legislative files."
  2. "Content is synchronized nightly from ILGA production systems."
  3. "Automated systems should retrieve files from the repository rather than scraping ILGA.gov."
  4. "For interactive browsing and current legislative information, visit ILGA.gov." (the last word is the link)
- Footer: "Illinois General Assembly" / "Legislative Information System"

## 2. Every link address (the page has exactly two; no address written in plain text, no contact or documentation link)

| link text | href |
|---|---|
| Visit the Public File Repository | `https://ftp.ilga.gov/` |
| ILGA.gov | `https://www.ilga.gov/` |

The page does not echo any address of ours; nothing removed.

## 3. File types or folder layout

None named. The page gives no file types, folder names, schedule beyond "synchronized nightly", or file format.

Read: it is a deliberate non-browser-client block with the legislature's own pointer to a nightly-synchronized repository
at the ftp.ilga.gov host (the link says https, the host name says FTP; which protocols it serves is not stated here).
