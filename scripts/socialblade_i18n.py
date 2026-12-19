#!/usr/bin/env python3
"""Validate and render the SocialBlade Creator Stats localization pack.

Source of truth: socialblade-creator-stats/i18n/manifest.json (canonical facts) and
socialblade-creator-stats/i18n/<locale>.json (translated metadata, landing copy and
LLM summary). Rendered files are deterministic so `--check` can detect drift.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
I18N_DIR = REPO_ROOT / "socialblade-creator-stats" / "i18n"
MANIFEST_PATH = I18N_DIR / "manifest.json"
PRODUCT_README = REPO_ROOT / "socialblade-creator-stats" / "README.md"
ROOT_LLMS = REPO_ROOT / "llms.txt"

LOCALES = ("de", "es", "fr", "pt-BR", "ja", "ko")
DASH_CHARS = ("\u2014", "\u2013")
PLACEHOLDERS = ("TODO", "TBD", "Lorem ipsum", "{{", "}}")
REQUIRED_TECH_TAGS = ("socialblade", "youtube", "tiktok", "instagram", "twitch", "x402", "usdc", "base")
PLAN_IDS = ("x402", "free", "pro", "business")
COMPACT_SAMPLE_KEYS = {
    "input",
    "status",
    "reason",
    "platform",
    "username",
    "display_name",
    "profile_url",
    "audience_count",
    "audience_gain_7d",
    "audience_gain_30d",
    "audience_spike_dates",
    "spike_summary",
}


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def dump_json(data: dict) -> str:
    return json.dumps(data, ensure_ascii=False, indent=2) + "\n"


def locale_path(locale: str) -> Path:
    return I18N_DIR / f"{locale}.json"


def render_store_listing(locale_data: dict, manifest: dict) -> str:
    fields = locale_data["store_listing"]
    out = {
        "_meta": {
            "locale": locale_data["locale"],
            "hreflang": locale_data["hreflang"],
            "language_name": locale_data["language_name"],
            "default_locale": manifest["default_locale"],
            "source_listing_url": manifest["canonical"]["listing_url"],
            "source_record_updated_at": manifest["canonical"]["source_live_record_updated_at"],
            "attribution_url": manifest["canonical"]["listing_url"],
            "generated_from": f"socialblade-creator-stats/i18n/{locale_data['locale']}.json",
            "updated": locale_data["updated"],
        },
        "name": fields["name"],
        "seo_title": fields["seo_title"],
        "seo_description": fields["seo_description"],
        "description": fields["description"],
        "long_description": fields["long_description"],
        "tags": fields["tags"],
    }
    return dump_json(out)


def _language_nav(manifest: dict, locale_data: dict, all_locales: dict[str, dict], prefix: str) -> str:
    label = locale_data["landing"]["sections"]["nav_label"]
    parts = []
    for code in ("en", *LOCALES):
        if code == "en":
            name = "English"
            href = "../README.md" if prefix == "" else prefix + "../README.md"
        else:
            name = all_locales[code]["language_name"]
            href = f"README.{code}.md"
        if code == locale_data["locale"]:
            parts.append(f"**{name}**")
        else:
            parts.append(f"[{name}]({href})")
    return f"{label}: " + " | ".join(parts)


def render_landing_md(locale_data: dict, manifest: dict, all_locales: dict[str, dict]) -> str:
    landing = locale_data["landing"]
    sections = landing["sections"]
    canonical = manifest["canonical"]
    lines = [
        f"# {landing['headline']}",
        "",
        f"**{landing['subheadline']}**",
        "",
        _language_nav(manifest, locale_data, all_locales, ""),
        "",
        landing["summary"],
        "",
        f"## {sections['audience']}",
        "",
        landing["audience"],
        "",
        f"## {sections['benefits']}",
        "",
    ]
    for item in landing["benefits"]:
        lines.append(f"- **{item['title']}**: {item['text']}")
    lines += ["", f"## {sections['use_cases']}", ""]
    for item in landing["use_cases"]:
        lines.append(f"- {item}")
    lines += ["", f"## {sections['tools']}", "", landing["tools_intro"], ""]
    lines += [f"## {sections['pricing']}", "", landing["pricing_intro"], ""]
    for row in landing["pricing"]:
        lines.append(f"- **{row['name']}** ({row['price']}): {row['quota']}. {row['note']}")
    lines += ["", f"## {sections['install']}", "", landing["install_intro"], ""]
    for i, step in enumerate(landing["install_steps"], 1):
        lines.append(f"{i}. {step}")
    config = json.dumps(
        {
            "mcpServers": {
                "socialblade-creator-stats": {
                    "url": canonical["endpoint_url"],
                    "headers": {"Authorization": "Bearer YOUR_MCPIZE_KEY"},
                }
            }
        },
        ensure_ascii=False,
        indent=2,
    )
    curl = (
        "curl -s " + canonical["endpoint_url"] + " \\\n"
        '  -H "Content-Type: application/json" \\\n'
        '  -H "Accept: application/json, text/event-stream" \\\n'
        "  -d '{\"jsonrpc\":\"2.0\",\"id\":1,\"method\":\"tools/call\","
        "\"params\":{\"name\":\"get_creator_stats\","
        "\"arguments\":{\"profiles\":[\"@mkbhd\"]}}}'"
    )
    lines += ["", "```json", config, "```", "", "```bash", curl, "```", ""]
    lines += [f"## {sections['faq']}", ""]
    for item in landing["faq"]:
        lines += [f"### {item['question']}", "", item["answer"], ""]
    lines += [f"## {sections['links']}", ""]
    for link in landing["links"]:
        lines.append(f"- [{link['label']}]({link['url']})")
    lines += ["", landing["attribution"], ""]
    return "\n".join(lines)


def render_llms_txt(locale_data: dict, manifest: dict, all_locales: dict[str, dict]) -> str:
    llms = locale_data["llms"]
    sections = locale_data["landing"]["sections"]
    lines = [
        f"# {llms['title']}",
        "",
        f"> {llms['summary']}",
        "",
        _language_nav(manifest, locale_data, all_locales, ""),
        "",
        f"## {sections['facts']}",
        "",
    ]
    for fact in llms["facts"]:
        lines.append(f"- {fact}")
    lines += ["", f"## {sections['faq']}", ""]
    for item in locale_data["landing"]["faq"]:
        lines += [f"### {item['question']}", "", item["answer"], ""]
    lines += [f"## {sections['links']}", ""]
    for link in llms["links"]:
        lines.append(f"- [{link['label']}]({link['url']})")
    lines.append("")
    return "\n".join(lines)


def render_jsonld(locale_data: dict, manifest: dict) -> str:
    facts = manifest["facts"]
    canonical = manifest["canonical"]
    landing = locale_data["landing"]
    pricing_by_id = {row["id"]: row for row in landing["pricing"]}
    offers = [
        {
            "@type": "Offer",
            "name": pricing_by_id["free"]["name"],
            "price": "0",
            "priceCurrency": "USD",
            "description": pricing_by_id["free"]["quota"],
        },
        {
            "@type": "Offer",
            "name": pricing_by_id["pro"]["name"],
            "price": str(facts["pro_price_usd_month"]),
            "priceCurrency": "USD",
            "description": pricing_by_id["pro"]["quota"],
        },
        {
            "@type": "Offer",
            "name": pricing_by_id["business"]["name"],
            "price": str(facts["business_price_usd_month"]),
            "priceCurrency": "USD",
            "description": pricing_by_id["business"]["quota"],
        },
        {
            "@type": "Offer",
            "name": pricing_by_id["x402"]["name"],
            "price": "0.01",
            "priceCurrency": "USDC",
            "description": pricing_by_id["x402"]["quota"],
        },
    ]
    graph = [
        {
            "@type": "SoftwareApplication",
            "name": locale_data["store_listing"]["name"],
            "alternateName": "SocialBlade Creator Stats",
            "applicationCategory": "DeveloperApplication",
            "operatingSystem": "Any",
            "inLanguage": locale_data["locale"],
            "description": locale_data["store_listing"]["description"],
            "url": manifest["hreflang"][locale_data["locale"]],
            "isAccessibleForFree": True,
            "creator": {"@type": "Organization", "name": "benthepythondev", "url": canonical["repo_url"]},
            "sameAs": [canonical["listing_url"], canonical["glama_url"], canonical["repo_url"]],
            "offers": offers,
        },
        {
            "@type": "FAQPage",
            "inLanguage": locale_data["locale"],
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": item["question"],
                    "acceptedAnswer": {"@type": "Answer", "text": item["answer"]},
                }
                for item in landing["faq"]
            ],
        },
    ]
    return dump_json({"@context": "https://schema.org", "@graph": graph})


def render_hreflang(manifest: dict) -> str:
    alternates = [
        {"hreflang": locale, "href": manifest["hreflang"][locale]}
        for locale in LOCALES
    ]
    alternates.append({"hreflang": "x-default", "href": manifest["hreflang"]["x-default"]})
    return dump_json({"default_locale": manifest["default_locale"], "alternates": alternates})


def render_outputs(manifest: dict, all_locales: dict[str, dict]) -> dict[Path, str]:
    out: dict[Path, str] = {}
    for locale in LOCALES:
        data = all_locales[locale]
        out[I18N_DIR / f"mcpize-listing.{locale}.json"] = render_store_listing(data, manifest)
        out[I18N_DIR / f"README.{locale}.md"] = render_landing_md(data, manifest, all_locales)
        out[I18N_DIR / f"llms.{locale}.txt"] = render_llms_txt(data, manifest, all_locales)
        out[I18N_DIR / f"schema.{locale}.jsonld"] = render_jsonld(data, manifest)
    out[I18N_DIR / "hreflang.json"] = render_hreflang(manifest)
    return out


def _shape(value) -> tuple:
    if isinstance(value, dict):
        return ("dict", tuple((k, _shape(v)) for k, v in sorted(value.items())))
    if isinstance(value, list):
        return ("list", tuple(_shape(v) for v in value[:1]))
    if isinstance(value, str):
        return ("str",)
    return (type(value).__name__,)


def _strings(value) -> list[str]:
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        return [s for v in value.values() for s in _strings(v)]
    if isinstance(value, list):
        return [s for v in value for s in _strings(v)]
    return []


def _normalize_digits(text: str) -> str:
    return re.sub(r"(?<=\d)[.,\s\u00a0\u202f](?=\d)", "", text)


def _has_script(text: str, pattern: str, minimum: int) -> bool:
    return len(re.findall(pattern, text)) >= minimum


def validate_pack() -> list[str]:
    errors: list[str] = []
    if not MANIFEST_PATH.is_file():
        return [f"missing {MANIFEST_PATH}"]
    manifest = load_json(MANIFEST_PATH)
    facts = manifest.get("facts") or {}
    canonical = manifest.get("canonical") or {}
    if tuple(manifest.get("locales") or ()) != LOCALES:
        errors.append(f"manifest locales must be {LOCALES}")
    expected_tools = facts.get("tools") or []
    if len(expected_tools) != facts.get("tool_count"):
        errors.append("manifest tools length does not match tool_count")
    all_locales: dict[str, dict] = {}
    for locale in LOCALES:
        path = locale_path(locale)
        if not path.is_file():
            errors.append(f"missing locale file {path.name}")
            continue
        try:
            data = load_json(path)
        except ValueError as exc:
            errors.append(f"{path.name}: invalid JSON ({exc})")
            continue
        all_locales[locale] = data
    if len(all_locales) != len(LOCALES):
        return errors

    baseline_shape = _shape(all_locales[LOCALES[0]])
    for locale, data in all_locales.items():
        prefix = f"{locale}:"
        if data.get("locale") != locale or data.get("hreflang") != locale:
            errors.append(f"{prefix} locale/hreflang mismatch")
        if data.get("direction") != "ltr":
            errors.append(f"{prefix} direction must be ltr")
        if data.get("source") != "en":
            errors.append(f"{prefix} source must be en")
        if data.get("updated") != manifest.get("updated"):
            errors.append(f"{prefix} updated date differs from manifest")
        if not str(data.get("language_name") or "").strip():
            errors.append(f"{prefix} empty language_name")
        if _shape(data) != baseline_shape:
            errors.append(f"{prefix} locale JSON shape differs from {LOCALES[0]}")
        for text in _strings(data):
            if not text.strip():
                errors.append(f"{prefix} empty string")
            if any(ch in text for ch in DASH_CHARS):
                errors.append(f"{prefix} em/en dash found in copy: {text[:60]!r}")
            for ph in PLACEHOLDERS:
                if ph in text:
                    errors.append(f"{prefix} placeholder {ph!r} in copy")
        listing = data.get("store_listing") or {}
        landing = data.get("landing") or {}
        llms = data.get("llms") or {}
        long_desc = listing.get("long_description") or ""
        sections = landing.get("sections") or {}
        for key in ("nav_label", "audience", "benefits", "use_cases", "tools", "pricing", "install", "faq", "links", "facts"):
            if not str(sections.get(key) or "").strip():
                errors.append(f"{prefix} missing landing.sections.{key}")
        # Facts in long description and tools list.
        norm_long = _normalize_digits(long_desc)
        for token in (str(facts["tool_count"]), "$0.01", "USDC", "Base", "$9", "$29", "50"):
            if token not in long_desc:
                errors.append(f"{prefix} long_description missing required fact token {token!r}")
        for number in (facts["pro_calls_per_month"], facts["business_calls_per_month"]):
            if str(number) not in norm_long:
                errors.append(f"{prefix} long_description missing call quota {number}")
        for tool in expected_tools:
            if tool not in long_desc:
                errors.append(f"{prefix} long_description missing tool {tool}")
        block = re.search(r"```json\n(.*?)\n```", long_desc, re.S)
        if not block:
            errors.append(f"{prefix} long_description missing compact JSON sample block")
        else:
            try:
                rows = json.loads(block.group(1))
                if len(rows) != 1 or set(rows[0]) != COMPACT_SAMPLE_KEYS:
                    errors.append(f"{prefix} compact JSON sample keys drifted")
            except ValueError as exc:
                errors.append(f"{prefix} compact JSON sample invalid ({exc})")
        if 'fields: ["all"]' not in long_desc:
            errors.append(f"{prefix} long_description must document fields: [\"all\"]")
        # Store tags.
        tags = listing.get("tags") or []
        if not isinstance(tags, list) or len(tags) < 14 or len(set(tags)) != len(tags):
            errors.append(f"{prefix} tags must be a unique list of at least 14 entries")
        lower_tags = {str(t).lower() for t in tags}
        for tag in REQUIRED_TECH_TAGS:
            if tag not in lower_tags:
                errors.append(f"{prefix} missing technical tag {tag!r}")
        # Pricing rows.
        pricing = landing.get("pricing") or []
        if tuple(row.get("id") for row in pricing) != PLAN_IDS:
            errors.append(f"{prefix} pricing plan ids must be {PLAN_IDS}")
        else:
            by_id = {row["id"]: row for row in pricing}
            if "$0.01" not in by_id["x402"]["price"] or "USDC" not in by_id["x402"]["price"]:
                errors.append(f"{prefix} x402 price must show $0.01 USDC")
            if "$0" not in by_id["free"]["price"]:
                errors.append(f"{prefix} Free price must show $0")
            if str(facts["pro_price_usd_month"]) not in by_id["pro"]["price"]:
                errors.append(f"{prefix} Pro price must match canonical")
            if str(facts["business_price_usd_month"]) not in by_id["business"]["price"]:
                errors.append(f"{prefix} Business price must match canonical")
            for plan_id, fact_key in (
                ("free", "free_calls_per_month"),
                ("pro", "pro_calls_per_month"),
                ("business", "business_calls_per_month"),
            ):
                row_text = _normalize_digits(f"{by_id[plan_id]['quota']} {by_id[plan_id]['note']}")
                if str(facts[fact_key]) not in row_text:
                    errors.append(f"{prefix} {plan_id} plan missing quota {facts[fact_key]}")
        # FAQ in landing and long description.
        faq = landing.get("faq") or []
        if len(faq) < 5:
            errors.append(f"{prefix} landing.faq must have at least 5 entries")
        for item in faq:
            q, a = item.get("question", ""), item.get("answer", "")
            if len(q) < 12 or len(a) < 40:
                errors.append(f"{prefix} FAQ entry too short: {q[:40]!r}")
            if q not in long_desc:
                errors.append(f"{prefix} FAQ question missing from long_description: {q[:60]!r}")
            if a not in long_desc:
                errors.append(f"{prefix} FAQ answer missing from long_description: {q[:60]!r}")
        # Links in landing and llms.
        landing_urls = {link.get("url") for link in landing.get("links") or []}
        for required in (canonical.get("listing_url"), canonical.get("repo_url"), canonical.get("landing_url")):
            if required not in landing_urls:
                errors.append(f"{prefix} landing.links missing {required}")
        llms_urls = {link.get("url") for link in llms.get("links") or []}
        if canonical.get("listing_url") not in llms_urls:
            errors.append(f"{prefix} llms.links missing the live MCPize listing link")
        if len(llms.get("facts") or []) < 5:
            errors.append(f"{prefix} llms.facts must have at least 5 entries")
        if len(llms.get("summary") or "") < 80:
            errors.append(f"{prefix} llms.summary too short")
        # Install instructions include endpoint, auth/x402 and call.
        landing_text = " ".join(_strings(landing))
        for token in (canonical["endpoint_url"], "Authorization", "Bearer", "x402", "tools/call", "get_creator_stats"):
            if token not in landing_text:
                errors.append(f"{prefix} landing copy missing setup token {token!r}")
        # Language-specific script sanity.
        rendered_all = long_desc + " " + (listing.get("description") or "")
        if locale == "ja" and not _has_script(rendered_all, r"[\u3040-\u30ff\u4e00-\u9fff]", 30):
            errors.append("ja: copy does not look like Japanese")
        if locale == "ko" and not _has_script(rendered_all, r"[\uac00-\ud7af]", 20):
            errors.append("ko: copy does not look like Korean")
        if locale in ("de", "es", "fr", "pt-BR") and not _has_script(rendered_all, r"[^\x00-\x7f]", 20):
            errors.append(f"{prefix} copy has too little locale-specific text")
    # Locales must not share the same description or long description.
    for field in ("description", "long_description", "seo_description"):
        values = [all_locales[loc]["store_listing"][field] for loc in LOCALES]
        if len(set(values)) != len(values):
            errors.append(f"store_listing.{field} is duplicated across locales")
    # Rendered outputs must match committed files exactly.
    try:
        expected = render_outputs(manifest, all_locales)
    except KeyError as exc:
        errors.append(f"render failed: missing key {exc}")
        expected = {}
    for path, content in expected.items():
        if not path.is_file():
            errors.append(f"missing rendered file {path.relative_to(REPO_ROOT)}")
        elif path.read_text(encoding="utf-8") != content:
            errors.append(f"rendered file out of date: {path.relative_to(REPO_ROOT)} (run --render)")
    # Structured data validation.
    for locale in LOCALES:
        path = I18N_DIR / f"schema.{locale}.jsonld"
        if not path.is_file():
            continue
        try:
            doc = json.loads(path.read_text(encoding="utf-8"))
        except ValueError as exc:
            errors.append(f"schema.{locale}.jsonld invalid JSON ({exc})")
            continue
        graph = doc.get("@graph") or []
        types = [node.get("@type") for node in graph]
        if types != ["SoftwareApplication", "FAQPage"]:
            errors.append(f"schema.{locale}.jsonld must contain SoftwareApplication and FAQPage")
            continue
        app, faq_node = graph
        if app.get("description") != all_locales[locale]["store_listing"]["description"]:
            errors.append(f"schema.{locale}.jsonld description differs from store listing")
        if len(app.get("offers") or []) != 4:
            errors.append(f"schema.{locale}.jsonld must have 4 offers")
        if len(faq_node.get("mainEntity") or []) != len(all_locales[locale]["landing"]["faq"]):
            errors.append(f"schema.{locale}.jsonld FAQ count differs from landing FAQ")
    # Hreflang map completeness.
    href_path = I18N_DIR / "hreflang.json"
    if href_path.is_file():
        href = load_json(href_path)
        alts = href.get("alternates") or []
        codes = [a.get("hreflang") for a in alts]
        if codes != [*LOCALES, "x-default"]:
            errors.append("hreflang.json alternates must cover all locales plus x-default")
        if any(not str(a.get("href") or "").startswith("https://") for a in alts):
            errors.append("hreflang.json hrefs must be https URLs")
    # Public README and root llms.txt must link every localized page.
    if PRODUCT_README.is_file():
        readme = PRODUCT_README.read_text(encoding="utf-8")
        for locale in LOCALES:
            if f"i18n/README.{locale}.md" not in readme:
                errors.append(f"socialblade-creator-stats/README.md missing link to i18n/README.{locale}.md")
    else:
        errors.append("missing socialblade-creator-stats/README.md")
    if ROOT_LLMS.is_file():
        root_llms = ROOT_LLMS.read_text(encoding="utf-8")
        for locale in LOCALES:
            if f"i18n/llms.{locale}.txt" not in root_llms:
                errors.append(f"llms.txt missing link to i18n/llms.{locale}.txt")
    else:
        errors.append("missing llms.txt")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Render or validate the SocialBlade Creator Stats i18n pack.")
    parser.add_argument("--render", action="store_true", help="write rendered listing, landing, llms and schema files")
    parser.add_argument("--check", action="store_true", help="validate sources and rendered files (default)")
    args = parser.parse_args()
    manifest = load_json(MANIFEST_PATH)
    all_locales = {loc: load_json(locale_path(loc)) for loc in LOCALES}
    if args.render:
        for path, content in render_outputs(manifest, all_locales).items():
            path.write_text(content, encoding="utf-8")
            print(f"wrote {path.relative_to(REPO_ROOT)}")
    if args.check or not args.render:
        errors = validate_pack()
        if errors:
            print("i18n validation failed:", file=sys.stderr)
            for err in errors:
                print(f"- {err}", file=sys.stderr)
            return 1
        print(f"i18n validation passed: {len(LOCALES)} locales, {len(render_outputs(manifest, all_locales))} rendered files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
