from fastapi import APIRouter
from pydantic import BaseModel
from backend.core.planner import plan
from backend.services.actions import execute
from backend.core.memory import save_command
from backend.core.predictor import predict_next_action
from backend.core.connectivity import check_internet

router = APIRouter()

class CommandRequest(BaseModel):
    text: str

class ExecutePlanRequest(BaseModel):
    plan: dict

@router.get("/status")
async def get_status():
    is_online = check_internet()
    return {"online": is_online}

@router.post("/command")
async def process_command(req: CommandRequest):
    print(f"Received command: {req.text}")
    
    # 1. Plan
    plan_data = plan(req.text)
    
    # 2. Check Permissions (simplified logic for API)
    if plan_data.get("needs_permission"):
        return {
            "status": "pending_approval", 
            "plan": plan_data,
            "message": "This action requires approval."
        }

    # 3. Execute
    results = []
    for action in plan_data.get("actions", []):
        res = execute(action)
        results.append(f"Executed {action['type']}")
        # Include search results in response if available
        if action['type'] == 'search_web' and res:
            results.append(f"Search Result: {res}")
        
    # 4. Save
    save_command(req.text, plan_data)
    
    # 5. Predict Next
    prediction = predict_next_action()
    
    return {
        "status": "success", 
        "plan": plan_data, 
        "results": results,
        "prediction": prediction
    }

@router.post("/execute_plan")
async def execute_approved_plan(req: ExecutePlanRequest):
    plan_data = req.plan

    # The client must not be able to sidestep the approval gate that /command
    # enforces. A plan that still needs permission is rejected here.
    if plan_data.get("needs_permission"):
        return {
            "status": "pending_approval",
            "plan": plan_data,
            "message": "This action requires approval.",
        }

    results = []
    for action in plan_data.get("actions", []):
        execute(action)
        results.append(f"Executed {action['type']}")
    
    save_command("Approved Plan Execution", plan_data)
    
    return {"status": "executed", "results": results}
