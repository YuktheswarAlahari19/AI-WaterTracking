from fastapi import FastAPI , HTTPException
from pydantic import BaseModel
from src.agent import WaterIntakeAgent
from src.database import log_intake, get_intake_history,delete_userid,user_exsists
from src.logger import log_message


app = FastAPI()
agent = WaterIntakeAgent()

class WaterIntakeRequest(BaseModel):
    user_id:str
    intake_ml: int

@app.post("/log-intake")
async def log_water_intake(request:WaterIntakeRequest):
    log_intake(request.user_id, request.intake_ml)
    analysis = agent.analyze_intake(request.intake_ml)
    log_message(f'User {request.user_id} logged {request.intake_ml}')
    return {"message": "Water intake logged successfully", "analysis": analysis}

@app.get('/history/{user_id}')
async def get_water_history(user_id:str):
    history  = get_intake_history(user_id)
    if not history:
        raise HTTPException(status_code=404, detail="User not found")
    return {"user_id":user_id, "history":history}

@app.delete('/remove/{user_id}')
async def remove_user(user_id:str):

    if not user_exsists(user_id):
        raise HTTPException(status_code=404, detail="User not found")
    delete_userid(user_id)

    return {"message" : f"The user {user_id} has been removed"}
