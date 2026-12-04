# Content inventory, privacy and ethics

## 1. Content inventory (all items exist in KK, RU and EN in `lang/*.json`)
| Item | Page | Source / owner | Status |
|---|---|---|---|
| Name (Kamshat Baktygerey) | all | Kamshat | Public |
| Major, year, university (KBTU, Information Systems, 3rd year) | Home, Education | Kamshat | Public |
| School (Lyceum No. 11, Aktau, 2024, with honours) | Education, Hobbies | Kamshat | Public |
| Course descriptions (4 courses) | Education | Kamshat's own coursework 2026 | Public |
| Projects: Smart Campus, Jedel.Group ERP, BI dashboard, this site | Projects | Kamshat; Jedel.Group is a team project (public repo bekksr/jedel-group-database), only her role is described | Public |
| Hobbies: drawing, piano, guitar, dombra, cooking | Hobbies | Kamshat | Public |
| Achievements: honours diploma, olympiad participation, philharmonic music studies, school activist | Hobbies | Kamshat (self-reported, no certificates published) | Public |
| Clubs: Faces, Mountain Kings, Running club | Hobbies, Home | Kamshat; club descriptions kept general | Public — Kamshat to confirm wording |
| Future plans (ML, helping people) | Home | Kamshat | Public |
| Email kbaktygerey18@gmail.com, GitHub kamshat18 | Contact | Kamshat | Public (chosen by Kamshat) |
| 4 drawings (art-*.jpg) | Home, Hobbies | Drawn by Kamshat, signed "К.Б" / "Камшат" | Public; Instagram icon cropped from one photo |
| Portrait photo (kamshat-portrait.jpg) | Home | Photo of Kamshat provided by her; only she is in the photo | Public (chosen by Kamshat) |
| Guitar photo (guitar.jpg) | Hobbies | Photo of Kamshat; face not shown | Public |
| Piano photo (piano.jpg) | Hobbies | Provided by Kamshat | Public — Kamshat to confirm she took it |
| Cooking photo (cooking.jpg) | Hobbies | Provided by Kamshat | Public — Kamshat to confirm she took it |
| Favicon | all | Made for this project (SVG) | Public |
| Fonts | all | System fonts only, nothing downloaded | — |
| Phone number, home address, IIN, grades, transcript, certificates | — | — | **Omitted** |
| Exact date of birth, family details, photos of other people | — | — | **Omitted** |
| Private photos | — | — | **Private, not uploaded** (no login area) |

No other person appears in the photos, so no third-party permission is needed. Team project information is limited to the public repository and Kamshat's own role.

## 2. Privacy and ethical risk assessment
| Risk | What could go wrong | Mitigation |
|---|---|---|
| Oversharing | Phone, address or grades published; GPS location inside photo files | Omitted by rule; EXIF metadata removed when images were resized (checked with Pillow: empty EXIF) |
| Copyright | Using photos or drawings that belong to someone else | Only Kamshat's own drawings and photos; no stock images; no icon packs; code is original, MIT-licensed |
| False claims | AI adds achievements, roles or club activities that are not true | Every claim compared with Kamshat's own information; AI wording "helped organise school events" and "stage projects" removed because they were not confirmed |
| Bias in generated text | AI writes generic, overly promotional or stereotyped text, or awkward Kazakh | Text kept factual and short; Kazakh and Russian reviewed by Kamshat herself |
| Account security | Hosting, GitHub or email account taken over; passwords in the repository | No secrets in the repo; 2FA on GitHub and email; InfinityFree password not shared; 04_Demo.txt contains no passwords |
| Contact spam | Email address collected by bots | Accepted risk; a dedicated public email is used, no phone number |

## 3. Contact method
Email link and a mailto form. The form does not send data to any server; it only opens the visitor's own email app, so no personal data is stored on the website.
