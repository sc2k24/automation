from fastapi import APIRouter
from automation_hub.master import run_campaign

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])

@router.get("/run/{platform}")
def trigger_campaign(platform: str):
    """
    Trigger an automation campaign by platform.
    e.g. /dashboard/run/telegram
    """
    result = run_campaign(platform)
    return result
