"""Institutional Intelligence: a read-only, source-aware extension workspace."""
from __future__ import annotations

import pandas as pd
import streamlit as st

from modules.institutional_intelligence.catalog import AGENTS, INTEGRATIONS, MODELS, PLATFORMS, PROVIDERS, SCHOOLS, WIDGETS

_SECTIONS = ["Overview", "Schools & Engines", "Widget Catalog", "Data Providers", "Platforms & Open Source", "AI Models & Agents", "Skills & Plugins", "Implementation Roadmap"]


def _table(rows: list[dict], columns: list[str] | None = None) -> None:
    if not rows:
        st.info("No catalog entries.")
        return
    frame = pd.DataFrame(rows)
    if columns:
        frame = frame[columns]
    st.dataframe(frame, width="stretch", hide_index=True)


def render() -> None:
    st.title("Institutional Intelligence")
    st.caption("XPiX extension · independent analytical workspace · shared data and engines · read-only first increment")
    st.info("Research and decision-support only. This tab does not place orders. Provider status is an implementation inventory, not a live health check.")
    section = st.radio("Workspace", _SECTIONS, horizontal=True, key="institutional_intelligence_section", label_visibility="collapsed")

    if section == "Overview":
        a, b, c, d = st.columns(4)
        a.metric("Analytical schools", len(SCHOOLS))
        b.metric("Widget specifications", len(WIDGETS))
        c.metric("Provider records", len(PROVIDERS))
        d.metric("Specialist roles", len(AGENTS))
        st.subheader("Existing assets to reuse")
        _table([
            {"Existing module / surface":"Workspace market feeds","Current role":"OKX / Hyperliquid browser-side prices, book, tape and chart panels","Decision":"Reuse; do not duplicate feeds"},
            {"Existing module / surface":"modules/options_desk.py","Current role":"Deribit public BTC / ETH options and DVOL history","Decision":"Reuse; expand only after coverage review"},
            {"Existing module / surface":"modules/cboe_options.py + modules/gex.py","Current role":"Delayed unofficial US options parser and estimated GEX","Decision":"Experimental context; disclose limits"},
            {"Existing module / surface":"modules/options_flow.py","Current role":"Unusual Whales API client","Decision":"Paid key and live API validation required"},
            {"Existing module / surface":"modules/own_orderflow.py","Current role":"Pure calculations for trade VP, absorption and order blocks","Decision":"Reuse after tests and trade-feed wiring"},
            {"Existing module / surface":"modules/flow_manual.py","Current role":"Order-flow/options methods, evidence tiers and limitations","Decision":"Research reference"},
            {"Existing module / surface":"modules/fred_feed.py / intermarket.py","Current role":"Macro and cross-market context","Decision":"Reuse; normalize timestamps and revisions"},
            {"Existing module / surface":"modules/tia_page.py","Current role":"Broader TIA Director / institutional parent workspace","Decision":"Keep separate; this is the specialized market analytics lab"},
        ])
        st.subheader("Build principles")
        st.markdown("- Reuse existing provider adapters and calculation engines before adding new ones.\n- Keep executed trades, resting orders, estimates and model outputs as distinct evidence types.\n- Every metric carries source, event time, receive time, unit, delay and coverage.\n- No lookahead, no repainting claims without tests, no fabricated live data.\n- No execution or automatic orders in this extension.")

    elif section == "Schools & Engines":
        _table(SCHOOLS, ["name", "status", "existing", "gap"])
    elif section == "Widget Catalog":
        _table(WIDGETS, ["name", "school", "status", "data"])
    elif section == "Data Providers":
        _table(PROVIDERS, ["name", "markets", "status", "coverage", "cost"])
        st.caption("Free API access is not the same as permission to redistribute exchange data or display it to third parties.")
    elif section == "Platforms & Open Source":
        _table(PLATFORMS, ["name", "kind", "fit", "license"])
        st.caption("License and upstream terms must be checked at the exact commit before copying or embedding code.")
    elif section == "Skills & Plugins":
        _table(INTEGRATIONS, ["name", "kind", "status", "purpose"])
        st.caption("External plugins/MCP tools are optional adapters. They do not bypass the provider registry, licenses or read-only scopes.")
    elif section == "AI Models & Agents":
        st.subheader("Time-series model candidates")
        _table(MODELS, ["name", "use", "status"])
        st.subheader("Specialist agent registry")
        _table(AGENTS, ["name", "role"])
        st.caption("Models are research baselines, not autonomous trade-signal authorities. Evaluate model cards, weights, hardware and license before use.")
    elif section == "Implementation Roadmap":
        _table([
            {"phase":"0 · Audit & contracts","deliverable":"Inventory Workspace, TIA, Options, Order Flow, macro and tests; lock extension boundary","gate":"No duplicate provider or page conflict"},
            {"phase":"1 · Workspace shell","deliverable":"Dedicated tab, catalog, widget registry and evidence contracts","gate":"Navigation + AppTest; existing pages unchanged"},
            {"phase":"2 · Data foundation","deliverable":"Normalized provider registry, timestamp/quality metadata, cache and recorder","gate":"Reconnect, stale-data, sequence and rate-limit tests"},
            {"phase":"3 · Core microstructure","deliverable":"Trade-level Footprint, Delta/CVD, VP, TPO, DOM and liquidity replay","gate":"Real trades required; candle approximations labelled"},
            {"phase":"4 · Options intelligence","deliverable":"Deribit expansion, Cboe validation, licensed US options comparison, GEX/IV widgets","gate":"Dealer-sign assumptions and licensing disclosed"},
            {"phase":"5 · Schools & quant","deliverable":"ICT/SMC, Elliott/Gann/Harmonic, VWAP, macro, positioning and backtest adapters","gate":"No-lookahead and OOS validation"},
            {"phase":"6 · Agents & confluence","deliverable":"Specialist agents, model registry, disagreement and evidence scoring","gate":"Calibrated scores; correlated evidence not double-counted"},
            {"phase":"7 · Widget factory","deliverable":"Save, configure, embed and export widgets across XPiX pages","gate":"Isolation, compatibility and performance tests"},
        ])
        st.warning("Current increment is a registry and integration shell. Live analytics wiring is deliberately staged; no unverified data is displayed.")
