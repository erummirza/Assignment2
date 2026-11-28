# Messy text to JSON -Job Post Extractor

## Flow of Application
 application reads the job description from the command line, and reads extraction instructions from prompts/extract.txt.


The AI generates the JSON first. Then Pydantic validates the AI response. If validation fails, the application sends the validation error back to the AI and retries, up to three attempts. and save in json format

## AI used 
 Groq API
 pydantic for validation 

## Response from AI 
 Response is saved in json in samples folder  7 different responses

## System tries 3  time as per loop

## ## Test Cases

Under it, list the five sample descriptions and two edge cases. You can also mention the corresponding output filenames:
- sample1.json to sample5.json
- edge_case_empty.txt
- edge_case_junk.json