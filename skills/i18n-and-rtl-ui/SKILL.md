---
name: i18n-and-rtl-ui
description: Build interfaces that work in many languages and regions, including text expansion, right-to-left layouts, locale-aware dates, numbers, currency and plurals, fonts for different scripts, keyboards and names and addresses that do not fit Western assumptions. Use this skill whenever a product targets international users, when adding a language, when text gets clipped after translation, when Arabic or Hebrew support is needed, or when hard-coded strings and formats appear in UI code.
---

# International UI and right-to-left

Design for language and locale from the start. Retrofitting is expensive. This also makes the English version better because nothing is hard-coded or cramped.

## Strings

- Put all user-facing text in resource files with stable keys. No strings built by concatenating fragments, because grammar and word order differ.
- Use the platform message format for variables, plurals and gender (ICU style on the web, string catalogs on iOS, plurals resources on Android). English has two plural forms, other languages have up to six.
- Give translators context: where the string appears and what each variable means.
- Never embed text in images. Do not use idioms, puns or culture-specific metaphors.

## Space for text

- Expect 30-50% growth for some languages (German, Finnish, Russian) and tall glyphs in others (Thai, Devanagari, Arabic).
- Use flexible layouts: min and max widths, wrapping, grids that grow. No fixed-width buttons or tabs sized to English words.
- Allow two lines for labels where possible. Truncate only low-value text and offer the full text on demand.
- Test with pseudo-localization (long accented strings) before real translations arrive.

## Right-to-left (Arabic, Hebrew, Persian, Urdu)

- Use logical properties and start/end, not left/right: `margin-inline-start`, `padding-inline-end`, `text-align: start`, `inset-inline-start`. Use `dir="rtl"` or the platform layout direction.
- Mirror the layout: navigation, back arrows, progress bars, sliders, list indicators, swipe gestures, carousels and step order flow right to left.
- Do not mirror: media controls (play, rewind), clocks, charts that show time direction by convention, logos, phone numbers, and most numerals and code.
- Icons with direction (arrows, undo, send) flip. Neutral icons do not.
- Mixed text (a Latin brand inside Arabic) needs correct bidirectional handling. Use the `bdi` element or isolates for user-generated text.
- Test with real RTL content, not just a flipped layout.

## Formats

| Data | Do |
|---|---|
| Dates and times | Format with the locale API. Show the time zone when it matters. Avoid MM/DD/YY in text, use month names or locale formats |
| Numbers | Locale separators and numeral systems. Never concatenate digits manually |
| Currency | Format with currency code and locale. Store amounts as integers in minor units |
| Units | Offer metric and imperial by locale. Convert in the display layer only |
| Lists | Locale-aware list joining ("a, b, and c" differs by language) |
| Sorting and search | Locale-aware collation, accent-insensitive matching where sensible |
| First day of week | From locale, not assumed Sunday or Monday |

## People, addresses, phones

- Names: one full-name field or given and family fields without assuming order, length or a middle name. Allow any characters, accents and spaces.
- Addresses: country first, then a form that adapts to the country. Do not require a state or a postcode where none exists.
- Phone numbers: accept international formats with a country picker, store in E.164.
- Do not infer language from country, or country from language. Let people choose.
- Avoid gendered titles and forced salutations.

## Fonts and input

- Use fonts that cover the target scripts. Set a `lang` attribute so the correct glyph variants and hyphenation apply, especially for CJK.
- Line height needs more room for some scripts. Do not use letter-spacing on cursive scripts such as Arabic.
- Support input methods: composition events for CJK, right-to-left caret, correct keyboards through input types.

## Language switching

- Show language names in their own language ("Deutsch", "العربية", "日本語"). Do not use flags for languages.
- Remember the choice, switch without a restart where possible, and keep the person's place.

## Check

1. Switch to a long language and a right-to-left language. Look at every screen.
2. Search for hard-coded strings, formats and left/right values in code.
3. Confirm dates, numbers and currency change with locale.
4. Confirm screen readers pick the right language.
