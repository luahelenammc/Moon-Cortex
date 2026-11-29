<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Compatibility, version drift and claim limits

Blogger themes vary across template generations, vendor customizations, widgets, data bindings and browser behavior. This module defines a method for inspecting those differences; it does not certify compatibility with every theme or guarantee that every documented construct is accepted in every current template.

## 1. Compatibility dimensions

A compatibility assessment should identify theme generation or template family, if known; custom/vendor modifications; widget types and settings; namespaces and data expressions; pageType and mobile branches; CSS and JavaScript conventions; browser/viewport used for rendering; external fonts, scripts, images and embeds; editor mode and platform UI version; supported owner permissions and available execution surface.

If a dimension is unknown, label it unknown. Do not infer the template family from its color palette or from a familiar CSS class.

## 2. Template families and legacy behavior

A current Blogger help article may describe the Layouts template language, while a particular blog can contain older or heavily modified markup. A theme can also preserve older widgets while using newer CSS. Treat the theme export as the actual specimen.

When an official help page documents a feature, use that as the current product reference. If the live theme behaves differently, record the observed divergence and avoid generalizing it to all blogs. When a feature is not documented or the behavior is unclear, prefer a reversible experiment in a suitable owner-controlled test context.

## 3. Platform API versus theme editing

Blogger API v3 documents content resources and operations such as posts and pages. Do not infer theme upload/edit capability from the existence of a content API. A theme change should use the official Blogger theme UI or another explicitly documented and verified capability.

If a future official API introduces theme resources, update this document only after verifying the official reference, authentication requirements, mutation semantics and readback behavior. Do not add an undocumented endpoint based on guesswork.

## 4. Browser and device compatibility

A rendered result can differ because of font availability and fallback; browser CSS support; viewport width and zoom; device pixel ratio; reduced-motion settings; touch versus hover; delayed image/font loading; cached CSS or scripts; embedded preview restrictions; and mobile-specific Blogger widget branches.

State the browser and viewport used for QA. A single desktop screenshot does not prove mobile compatibility. A preview in an embedded frame does not prove every public route.

## 5. Version drift

Refresh official product references when Blogger changes its editor or Theme menu; new template tags or data tags are documented; the Blogger API adds or removes resources; the account/permission model changes; an observed theme family starts behaving differently; or a platform error message changes materially.

A source refresh should update the reference table, affected operational guidance and tests. Do not rewrite the entire module for a UI label change. Conversely, do not leave an outdated operation sequence in the canonical Director after the product changes.

## 6. What the module does not certify

This module does not certify that every Blogger theme parses or saves; a generic XML parser matches Blogger's parser; every CSS or JavaScript construct is supported; every third-party widget is safe; a theme is fully accessible; every post has been inspected; a Cloud Browser is available or authenticated; an API can edit theme XML; a successful save guarantees correct rendering; or a backup restores every external image, embed or service.

A public release is a reusable method and reference implementation, not a platform certification.


<!-- MOON-CORTEX-PUBLIC-STAMP -->

---

> 🌙 **Moon Cortex** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Cortex/blob/main/LICENSING.md) · [Moon Source bridge](https://github.com/luahelenammc/Moon-Source).
