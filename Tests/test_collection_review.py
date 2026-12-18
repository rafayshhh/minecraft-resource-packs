from Tools.collection_review import audit


def test_collection_coverage_branding_and_legacy_consistency():
    result=audit()
    assert result['coverage_per_edition']==233
    assert result['total_textures']==699
    assert result['identical_specialized_atlases']==33


def test_legacy_urls_match_publication_gallery(tmp_path, monkeypatch):
    from Tools import collection_review as review

    tracked = review.DEST
    monkeypatch.setattr(review, "DEST", tmp_path)
    review.boards()
    assert set(p.name for p in tmp_path.iterdir()) == set(review.LEGACY_IMAGES)
    for legacy, master in review.LEGACY_IMAGES.items():
        expected = (review.GALLERY / master).read_bytes()
        assert (tracked / legacy).read_bytes() == expected
        assert (tmp_path / legacy).read_bytes() == expected
