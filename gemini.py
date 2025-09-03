from google import genai
from google.genai import types
from config import api


def cooder(peep:str):
    print('hi')
    client=genai.Client(
        api_key=api
    )



    prompt=f'''
{peep}

    '''
    model='gemini-2.5-flash'

    contents=[
        types.Content(
            role="user",
            parts=[
                types.Part.from_text(text=prompt)
            ]
        )
    ]

    generate_content_config=types.GenerateContentConfig(
        response_mime_type='text/plain'
    )

    try:
        response=''
        for chunks in client.models.generate_content_stream(
            model=model,
            contents=contents,
            config=generate_content_config,

        ):
            response+=chunks.text
        return response
    except Exception as e:
        return f'exception error: {str(e)}'

