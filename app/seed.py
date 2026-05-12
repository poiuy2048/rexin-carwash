from sqlalchemy import select

from app.database import Base, SessionLocal, engine
from app.models import Admin, ServiceCategory, ServicePackage


def seed_data():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        has_category = db.scalar(select(ServiceCategory.id).limit(1))
        if has_category:
            return

        categories = [
            ServiceCategory(name="外观清洗", description="车身、轮毂、玻璃基础清洁", sort_order=1),
            ServiceCategory(name="内饰清洁", description="座椅、脚垫、中控台除尘护理", sort_order=2),
            ServiceCategory(name="精洗护理", description="细节缝隙清理与全车深度护理", sort_order=3),
            ServiceCategory(name="打蜡镀膜", description="漆面保护、增亮和抗污服务", sort_order=4),
        ]
        db.add_all(categories)
        db.flush()

        packages = [
            ServicePackage(
                category_id=categories[0].id,
                name="基础快洗套餐",
                level="基础",
                price=29.9,
                duration_minutes=20,
                description="车身冲洗、泡沫清洁、轮毂清洗、擦干交车。",
            ),
            ServicePackage(
                category_id=categories[0].id,
                name="标准焕新套餐",
                level="标准",
                price=49.9,
                duration_minutes=35,
                description="外观清洗、轮毂精洗、玻璃清洁、门边擦拭。",
                is_recommended=True,
            ),
            ServicePackage(
                category_id=categories[1].id,
                name="内饰清爽套餐",
                level="标准",
                price=69.9,
                duration_minutes=45,
                description="脚垫清洁、座椅吸尘、中控除尘、车内异味处理。",
            ),
            ServicePackage(
                category_id=categories[2].id,
                name="全车精洗套餐",
                level="精致",
                price=129.9,
                duration_minutes=90,
                description="外观精洗、内饰清洁、缝隙处理、轮胎上光。",
                is_recommended=True,
            ),
            ServicePackage(
                category_id=categories[3].id,
                name="尊享护理套餐",
                level="尊享",
                price=199.9,
                duration_minutes=120,
                description="全车精洗、漆面打蜡、玻璃护理、内饰养护。",
            ),
        ]
        db.add_all(packages)
        db.add(Admin(username="admin", password_hash="demo-admin"))
        db.commit()
    finally:
        db.close()


if __name__ == "__main__":
    seed_data()
