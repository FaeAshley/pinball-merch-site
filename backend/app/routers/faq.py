from fastapi import APIRouter

router = APIRouter()


@router.get("/faq")
def faq():
    return {
        "faqs": [
            {"q": "How long does shipping take?", "a": "2–5 business days."},
            {"q": "Do you offer returns?", "a": "We accept returns within 30 days."},
            {"q": "Do you ship internationally?", "a": "Yes, at calculated rates."}
        ]
    }