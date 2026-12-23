from src.search_logs import MAX_RESULTS, search_logs


def test_search_finds_info_lines_and_ignores_case():
    result = search_logs("data/app_server.log", "db_pool_size")

    assert result["total_matches"] == 1
    assert result["matches"][0]["line"] == 4
    assert "previous: 20" in result["matches"][0]["text"]


def test_search_without_keyword_reads_from_start_line():
    result = search_logs("data/app_server.log", start_line=9)

    assert [match["line"] for match in result["matches"]] == [9, 10]


def test_search_limits_results(tmp_path):
    log_file = tmp_path / "big.log"
    log_file.write_text("same line\n" * (MAX_RESULTS + 5), encoding="utf-8")

    result = search_logs(str(log_file), "same")

    assert result["total_matches"] == MAX_RESULTS + 5
    assert len(result["matches"]) == MAX_RESULTS
    assert result["truncated"] is True
