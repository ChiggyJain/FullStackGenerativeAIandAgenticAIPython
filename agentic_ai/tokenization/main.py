
import tiktoken

## openAI encoder model
## tiktoken is only for openAI LLM only

enc = tiktoken.encoding_for_model("gpt-4o")
text = "Hello Chirag"

### converted input-text into number-token for LLM understanding
convertedTxtIntoInputToken = enc.encode(text)
print(f"Input-Text:{text}, Generated-Token: {convertedTxtIntoInputToken}")

### converted input-token into human-readable language
# [13225, 113864, 348]
convertedInputTokenIntoText = enc.decode(convertedTxtIntoInputToken)
print(f"Input-Token:{convertedTxtIntoInputToken}, Generated-Token: {convertedInputTokenIntoText}")