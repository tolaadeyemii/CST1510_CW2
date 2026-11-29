import re
text = "Contact Ann on 07123 456789 or ann@mail.com. Bob: bob@work.org, 07987 654321."

phone = re.search(r"07\d{3} \d{6}", text)
if phone:
    print("First phone number:", phone.group())

emails = re.findall(r"[\w.-]+@[\w.-]+\.\w+", text)
print("Emails:", emails)

masked_text = re.sub(r"\d", "*", text)
print("Masked text:", masked_text)