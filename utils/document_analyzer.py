import re


def analyze_document(text):

    analysis = {}

    text_preview = text[:5000]

    # Document Type

    if "NATIONAL YOUTH SERVICE CORPS" in text.upper():
        analysis["type"] = "NYSC Posting Letter"

    elif "NEWSLETTER" in text.upper():
        analysis["type"] = "Newsletter"

    else:
        analysis["type"] = "General Document"

    # Organizations

    organizations = []

    possible_orgs = [
        "NYSC",
        "Ministry",
        "University",
        "College",
        "Institute",
        "Corporation",
        "Agency"
    ]

    lines = text.split("\n")

    for line in lines:

        for keyword in possible_orgs:

            if keyword.lower() in line.lower():

                organizations.append(
                    line.strip()
                )

    organizations = list(
        dict.fromkeys(organizations)
    )[:5]

    analysis["organizations"] = organizations

    # Dates

    dates = re.findall(
        r"\d{1,2}\s[A-Za-z]{3}\s\d{4}",
        text
    )

    analysis["dates"] = list(
        dict.fromkeys(dates)
    )[:10]

    # Word Count

    analysis["word_count"] = len(
        text.split()
    )

    return analysis