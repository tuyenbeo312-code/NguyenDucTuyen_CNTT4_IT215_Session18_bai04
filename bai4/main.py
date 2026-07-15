from fastapi import FastAPI
from database import engine
from app.models import student as model_student
from app.models import course as model_course
from app.models import enrollment as model_enrollment

from app.routers import registration as router_registration

model_student.Base.metadata.create_all(bind=engine)
model_course.Base.metadata.create_all(bind=engine)
model_enrollment.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Training Center API")

app.include_router(router_registration.router)


@app.get("/")
def root():
    return {"message": "Hệ thống quản lý trung tâm đào tạo đang hoạt động!"}
