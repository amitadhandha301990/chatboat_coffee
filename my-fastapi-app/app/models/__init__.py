from pydantic import BaseModel

class ExampleModel(BaseModel):
    id: int
    name: str
    description: str = None

# Exporting the models
__all__ = ["ExampleModel"]