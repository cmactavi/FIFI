from openai import OpenAI

client = OpenAI()

def generate_recipe(sorted_inventory):
    # Use ingredients that expire soon (first 5 items)
    ingredients = [item["name"] for item in sorted_inventory]

    ingredient_list = ", ".join(ingredients)

    prompt = f"""
    Create a different simple home recipe using a few of these ingredients (prioritize the items expiring but make it an appropriate dinner meal)(assume that there are regular food items in a pantry such as flour, pasta, rice and bread that can be used in recipes):
    {ingredient_list}

    Include:
    - Recipe name
    - Ingredients list
    - Step-by-step instructions
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a helpful cooking assistant."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7
    )

    return response.choices[0].message.content