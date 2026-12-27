import pytest

from scraper import extract_contacts


@pytest.mark.parametrize("url", [
    "https://www.netflix.com/browse",
    "https://www.dropbox.com/scl/abc",
    "https://www.wix.com/mysite",
])
def test_domains_ending_in_x_com_are_websites_not_twitter(url):
    result = extract_contacts(f"More here: {url}")
    assert result["twitter"] == []
    assert result["websites"] == [url]


@pytest.mark.parametrize("text", [
    "https://x.com/creator",
    "https://twitter.com/creator?s=20",
    "x.com/creator",
    "Twitter: @creator",
    "Twitter: https://twitter.com/creator",
])
def test_twitter_handles(text):
    assert extract_contacts(text)["twitter"] == ["creator"]


@pytest.mark.parametrize("text", [
    "https://www.instagram.com/some.creator/",
    "instagram.com/some.creator",
    "IG: @some.creator",
    "insta: some.creator",
    "Instagram @some.creator.",
    "Instagram: https://instagram.com/some.creator?igsh=1",
])
def test_instagram_handles(text):
    assert extract_contacts(text)["instagram"] == ["some.creator"]


@pytest.mark.parametrize("text", [
    "https://www.instagram.com/p/Cabc123/",
    "https://www.instagram.com/reel/Cabc123/",
    "follow my insta and subscribe",
    "Instagram:\nhttps://example.com",
])
def test_instagram_non_handles(text):
    assert extract_contacts(text)["instagram"] == []


def test_twitter_label_before_other_link_is_not_a_handle():
    assert extract_contacts("Twitter: https://example.com")["twitter"] == []


def test_same_handle_in_different_case_is_listed_once():
    assert extract_contacts("https://x.com/Creator https://x.com/creator")["twitter"] == ["Creator"]


def test_tiktok_handle():
    assert extract_contacts("https://www.tiktok.com/@some.creator")["tiktok"] == ["some.creator"]


def test_emails_are_lowercased_and_trimmed():
    assert extract_contacts("Mail Hello@Example.com.")["emails"] == ["hello@example.com"]


@pytest.mark.parametrize("phone", ["+1 555-010-1234", "(+91) 55501 01234", "(555) 010-1234", "+91 55501 01234", "+915550101234"])
def test_phone_formats(phone):
    assert extract_contacts(f"Call {phone} today")["phones"] == [phone]


@pytest.mark.parametrize("url", ["https://wa.me/915550101234", "https://api.whatsapp.com/send?phone=915550101234"])
def test_whatsapp_link_is_a_phone(url):
    assert extract_contacts(f"Chat: {url}")["phones"] == ["+915550101234"]


def test_whatsapp_link_does_not_repeat_a_written_number():
    assert extract_contacts("+91 55501 01234 https://wa.me/915550101234")["phones"] == ["+91 55501 01234"]


def test_phone_in_brackets_has_no_stray_bracket():
    assert extract_contacts("Call us (5550101234)")["phones"] == ["5550101234"]


@pytest.mark.parametrize("text", [
    "https://example.com/item/5550101234",
    "5550101234@example.com",
    "00:00 Intro\n12:34 Outro",
])
def test_digits_that_are_not_phones(text):
    assert extract_contacts(text)["phones"] == []


@pytest.mark.parametrize("text", ["", None])
def test_empty_description(text):
    assert not any(extract_contacts(text).values())
