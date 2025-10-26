from google import genai
from google.genai.types import GenerateContentConfig
from pydantic import BaseModel
from pprint import pprint

class Recipe(BaseModel):
    recipe_name: str
    ingredients: list[str]
    instructions: list[str]


client = genai.Client()

response = client.models.generate_content(
    model='gemini-2.5-flash',
    contents="""I have left over chicken, cheese and broccoli. Suggest a recipe.""" ,
    config=GenerateContentConfig(
        system_instruction="Include US and metric units.", #ALWAYS include us and metric! 
        response_mime_type='application/json',
        response_schema=Recipe
    )
)
print(response.text)

recipe = response.parsed # A recipe object
print(recipe.recipe_name)

for ingredients in recipe.ingredients:
    print(ingredients)

for step in recipe.instructions:
    print(step) 