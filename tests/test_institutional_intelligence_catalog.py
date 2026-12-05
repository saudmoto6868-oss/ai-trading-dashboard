from modules.institutional_intelligence.catalog import AGENTS, INTEGRATIONS, MODELS, PLATFORMS, PROVIDERS, SCHOOLS, WIDGETS


def test_catalog_ids_are_unique_per_registry():
    for rows in (AGENTS, INTEGRATIONS, MODELS, PLATFORMS, PROVIDERS, SCHOOLS, WIDGETS):
        ids = [row["id"] for row in rows]
        assert len(ids) == len(set(ids))


def test_catalog_entries_have_required_fields():
    for rows, required in (
        (AGENTS, {"id", "name", "role"}),
        (MODELS, {"id", "name", "use", "status"}),
        (PLATFORMS, {"id", "name", "kind", "fit", "license"}),
        (PROVIDERS, {"id", "name", "markets", "status", "coverage", "cost"}),
        (SCHOOLS, {"id", "name", "status", "existing", "gap"}),
        (WIDGETS, {"id", "name", "school", "status", "data"}),
    ):
        for row in rows:
            assert required.issubset(row)


def test_provider_statuses_distinguish_existing_from_candidates():
    statuses = {row["status"] for row in PROVIDERS}
    assert "connected_existing" in statuses
    assert "candidate_free_public" in statuses
    assert "code_only_paid_unverified" in statuses
    assert "experimental_unofficial" in statuses


def test_integrations_have_kind_and_status():
    assert INTEGRATIONS
    assert all({"id", "name", "kind", "status", "purpose"}.issubset(row) for row in INTEGRATIONS)
