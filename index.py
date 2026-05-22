from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer
#bot=jaddu
jaddu= ChatBot("chatbot",read_only=False , logic_adapters=["chatterbot.logic.BestMatch"])
#list_to_train=t
t = [
"hi",
"Hello! Welcome to Shoplaza. How can I assist you today?",

"hello",
"Hello! Thank you for contacting Shoplaza.",

"what is shoplaza",
"Shoplaza is a leading supplier of tissue paper and hygiene products for businesses worldwide.",

"what products do you sell",
"We supply toilet tissue, facial tissue, paper napkins, kitchen rolls, and jumbo tissue rolls.",

"do you sell tissue paper in bulk",
"Yes, we specialize in wholesale and bulk orders.",

"what is your MOQ",
"Our standard minimum order quantity is 10,000 units.",

"what ply options do you offer",
"We offer 1-ply, 2-ply, and 3-ply tissue products.",

"what is the gsm of your tissue paper",
"Our products are available from 28 GSM to 40 GSM depending on customer requirements.",

"are your products eco friendly",
"Yes, our products are made from responsibly sourced materials and are biodegradable.",

"can i get a quotation",
"Certainly. Please share your product specifications and required quantity.",

"do you provide samples",
"Yes, product samples are available upon request.",

"can i customize packaging",
"Yes, we offer custom packaging and private labeling services.",

"can you print my logo",
"Yes, OEM and private label branding options are available.",

"what certifications do you have",
"Our manufacturing partners comply with ISO 9001, FSC, and other international quality standards.",

"do you export internationally",
"Yes, we export products to customers worldwide.",

"which countries do you export to",
"We currently serve customers across North America, Europe, the Middle East, Africa, and Asia.",

"how long does shipping take",
"Shipping times depend on destination and order size.",

"what payment methods do you accept",
"We accept bank transfers, wire transfers, and other approved international payment methods.",

"can i become a distributor",
"Yes, we welcome distributor and reseller partnerships.",

"i own a hotel",
"We can provide premium hospitality tissue solutions for hotels and resorts.",

"i own a restaurant",
"We offer commercial napkins and tissue products suitable for restaurants and cafes.",

"i own a supermarket",
"We provide private label and wholesale supply solutions for supermarkets.",

"what is your return policy",
"Please contact customer support for assistance regarding returns and replacements.",

"how do i place an order",
"Please provide your requirements and our sales team will guide you through the ordering process.",

"where are you located",
"We operate through a global supplier and distribution network.",

"can i track my order",
"Yes. Please provide your order number for tracking assistance.",

"my order is delayed",
"We apologize for the inconvenience. Please share your order number so we can investigate.",

"what are your business hours",
"Our support team is available Monday through Friday from 9 AM to 6 PM.",

"do you have customer support",
"Yes, our customer support team is available to assist you with any questions.",

"what industries do you serve",
"We serve hotels, restaurants, supermarkets, distributors, hospitals, schools, and corporate clients.",

"do you manufacture products",
"We work with certified manufacturing partners to ensure consistent quality and supply.",

"can you supply large quantities",
"Yes, we are equipped to handle large-scale commercial orders.",

"what is your best selling product",
"Our most popular products include 2-ply toilet tissue, facial tissue boxes, and paper napkins.",

"how can i contact sales",
"Our sales team can assist you with quotations, samples, and product information.",

"thank you",
"You are welcome. We appreciate your interest in Shoplaza.",

"bye",
"Thank you for visiting Shoplaza. Have a great day."

]
#list_trainer=tt
tt=ListTrainer(jaddu)
tt.train(t) 
#user_response=u
while True :
    u=input("User: ")
    print("Jaddu: " + str(jaddu.get_response(u)))


