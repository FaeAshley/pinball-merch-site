from fastapi import APIRouter

router = APIRouter()


@router.get("/contact")
def contact():
    return {
        "email": "support@tiltlesspinball.com",
        "message": "Have questions or want to collaborate? Reach out anytime."
    }