# Version 2 verification

- `node --check app.js` and `node --check content.js`: passed.
- `python tests/check_links.py`: passed, 329 local links and asset references in 14 HTML files.
- Chromium offline preview: verified 13 projects, nine skill domains, SVG skill visuals, absence of hero image, QLoRA skill display, case-study contribution cards and jump navigation; no uncaught JavaScript exceptions in this targeted test.
- The longer regression run reached desktop, all case-study dialogs, gallery lightbox and mobile preview screenshot stages; its final completion was not confirmed. The targeted test completed successfully.
- Hosting, external URLs, cross-browser behavior, live email client and Lighthouse results are not verified. No deployment performed.
- The 3D hero uses mathematical Canvas projection, not Three.js/WebGL. Skill graphics are original SVG symbols and monograms, not official logos. Fine-tuning methods are presented as knowledge, not verified hands-on model training.
- Review the original downloadable resumes for contact information and conflicting details before public deployment. Private projects are identified as in development; no private source code is included.

## Version 3 verification
- JavaScript syntax and 327 local links/assets across 14 pages passed.
- Static checks confirmed exactly two résumé cards in the website and standalone preview, no ML Engineering PDF link, and removal of the requested skill and hero labels.
- Fresh browser testing could not complete because system Chromium blocked local file navigation. Full regression and hosted testing were not repeated.
