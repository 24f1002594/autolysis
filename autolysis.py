# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "chardet",
#     "jupyter",
#     "matplotlib",
#     "numpy",
#     "opencv-python",
#     "pandas",
#     "plotly",
#     "requests",
#     "scikit-learn",
#     "scipy",
#     "seaborn",
#     "statsmodels",
#     "torch",
#     "scikit-learn",
#     "statsmodels",
#     "networkx"
# ]
# ///

#Importing
import os, sys
import requests,_json
import pandas as pd
import base64, chardet

#Path of csv file
path = str(sys.argv[-1])

#Number of statements to analyse for
number = 4

#Open API Key from env variables
api_key = os.environ["AIPROXY_TOKEN"]

#ChatGpt request api function
def chatgpt(message):
    try:
        # Make the POST request to the OpenAI API
        response = requests.post(
            "http://aiproxy.sanand.workers.dev/openai/v1/chat/completions",
            headers={"Authorization": f"Bearer {api_key}"},
            json={
                "model": "gpt-4o-mini",
                "messages": message
            }
        )

        # Check if the response status code is 200 (OK)
        if response.status_code == 200:
            try:
                # Parse the response JSON and return the model's message content
                resp = (response.json()["choices"][0]["message"]["content"])
                if resp is not None: #Check for None response
                    return resp

                else:
                    print("None Response")

            except Exception as e:
                print(f"Error parsing JSON response: {str(e)}")
                print(f"Response Content: {response.json()}")

        # If status code isn't 200, handle non-OK responses
        else:
            error_message = response.json().get("error", {}).get("message", "Unknown error occurred.")
            print(f"Error: {response.status_code} - {error_message}")

    except requests.exceptions.RequestException as e:
        # Catch network or request-related errors
        print(f"Request failed: {str(e)}")
    except Exception as e:
        # Catch other unexpected errors
        print(f"An unexpected error occurred: {str(e)}")




#Other Functions

#Change image to base64
def base64_encode(file_path):
    with open(file_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode('utf-8')

#Get File Details
def file_details(file_path):
    # Detect the encoding of the file
    with open(file_path, 'rb') as file:
        raw_data = file.read()
        result = chardet.detect(raw_data)
        encoding = result['encoding']

    # Read the CSV file with the detected encoding
    df = pd.read_csv(file_path, encoding=encoding)

    description = f"File: {file_path}\nEncoding: {encoding}\n"

