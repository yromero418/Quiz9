import pytest
from engagement_engine import EngagementEngine


def test_initial_state():
    e = EngagementEngine("yahir")
    assert e.user_handle == "yahir"
    assert e.score == 0.0
    assert e.verified is False


def test_like_interaction():
    e = EngagementEngine("yahir")
    e.process_interaction("like", 3)
    assert e.score == 3


def test_comment_interaction():
    e = EngagementEngine("yahir")
    e.process_interaction("comment", 2)
    assert e.score == 10


def test_share_interaction():
    e = EngagementEngine("yahir")
    e.process_interaction("share", 1)
    assert e.score == 10


def test_invalid_interaction_type():
    e = EngagementEngine("yahir")
    result = e.process_interaction("follow", 5)
    assert result is False
    assert e.score == 0


def test_negative_count():
    e = EngagementEngine("yahir")
    with pytest.raises(ValueError):
        e.process_interaction("like", -1)


def test_verified_multiplier():
    e = EngagementEngine("vip", verified=True)
    e.process_interaction("share", 2)
    assert e.score == 30  # 20 * 1.5


def test_tier_newbie():
    e = EngagementEngine("yahir")
    e.score = 50
    assert e.get_tier() == "Newbie"


def test_tier_influencer():
    e = EngagementEngine("yahir")
    e.score = 500
    assert e.get_tier() == "Influencer"


def test_tier_icon():
    e = EngagementEngine("yahir")
    e.score = 1500
    assert e.get_tier() == "Icon"


def test_penalty_reduces_score():
    e = EngagementEngine("yahir")
    e.score = 200
    e.apply_penalty(1)
    assert pytest.approx(e.score) == 160


def test_penalty_zero_floor():
    e = EngagementEngine("yahir")
    e.score = 10
    e.apply_penalty(10)
    assert e.score == 0


def test_penalty_disables_verified():
    e = EngagementEngine("yahir", verified=True)
    e.score = 100
    e.apply_penalty(11)
    assert e.verified is False
