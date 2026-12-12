from Tools.collection_review import audit


def test_collection_coverage_branding_and_legacy_consistency():
    result=audit()
    assert result['coverage_per_edition']==233
    assert result['total_textures']==699
    assert result['identical_specialized_atlases']==33
