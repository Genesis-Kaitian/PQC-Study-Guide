"""Keep the lesson sequence independent of course and stage landing pages."""


def on_nav(nav, **kwargs):
    previous = None
    for page in nav.pages:
        page.previous_page = page.next_page = None
        if page.is_index:
            continue
        page.previous_page = previous
        if previous:
            previous.next_page = page
        previous = page
    return nav
