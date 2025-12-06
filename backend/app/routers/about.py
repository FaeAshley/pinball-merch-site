from fastapi import APIRouter

router = APIRouter()

@router.get("/about")
def about():
    return {
        "title": "About Tiltless Pinball",
        "content": "We create sarcastic, community-driven pinball merch made with love and chaos."
    }