from groq import Groq

client = Groq(api_key="")

def get_comletion(prompt):
    response=client.chat.completions.create(
        model="llama3-70b-8192",
        messages=[{"role":"user", "content":prompt}]
          
           )
    return response.choices[0].message.content

customer_review = """I bought this phone a week ago, and the experience was disappointing. 
First, it arrived two weeks late. 
Second, when I opened the box, I found a large scratch on the screen. 
I tried contacting customer support, but the response was very slow — it took three days to reply. 
When I sent photos, they said they’d send a replacement, but after five days, I still haven’t received anything. 
I wouldn’t recommend buying from this store at all. 
The product itself is technically good, but the delivery and customer service are terrible.
 """


prompt_infer = f""" Analyze this customer review and return a JSON object with:
- sentiment (positive / negative / neutral)
- keywords (list of key issues or praises)
- summary (one-sentence summary of the complaint or praise)

<text>
{customer_review}
</text>

Important: Only use information from the text. Do not invent details.
"""
analysis = get_comletion(prompt_infer)
print(analysis)

prompt_expand = f"""
Based on this review:
<texe>
{customer_review}
</text>
Write a professional and polite customer service response that:
- Apologizes for the inconvenience.
- Assures the customer the issue will be investigated.
- Offers a free replacement.
- Asks for the order number to proceed.
- Is under 100 words.
- Signed: "Customer Support Team, YourOnlineStore"
"""
reply = get_comletion(prompt_expand)
print(reply)

# save full report to text file
with open("customer_analysis_reprot.txt","w", encoding="utf-8") as file:
    file.write("Customer Review Analysis Report\n")
    file.write("="*50 + "\n\n")
    file.write("review:\n")
    file.write(customer_review +"\n\n")
    file.write("Analysis:\n")
    file.write(analysis+"\n\n")
    file.write("response:\n")
    file.write(reply+"\n\n")

    print("\ncustomer_analysis_reprot.txt")










    
    
    




