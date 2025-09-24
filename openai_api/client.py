from openai import OpenAI


client = OpenAI(
        api_key="****"
    )


def get_car_ai_bio(model, brand, year):
    prompt = '''
    Me mostre um descrição de vendas para o carro {} {} {} em apenas 250 caracteres. Fale coisas específicas desse modelo.
    Descreva especificações técnicas desse modelo de carro.
    '''
    
    response = client.chat.completions.create(
        model='gpt-4o-mini',
        messages=[
            {
                "role": "user",
                "content": prompt.format(model, brand, year)
            }
        ],
        max_tokens=1000,
    )
    bio_content = response.choices[0].message.content
    return bio_content.strip()