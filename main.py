import streamlit as st

class SalesAgentsOrchestrator:
    def __init__(self):
        self.agents = {
            "discovery": {
                "product": self.product_discovery_ai,
                "discount": self.discount_adviser_agent,
                "profile": self.profile_matcher_agent,
                "segment": self.segment_recommendations,
            },
            "engagement": {
                "upsell": self.upsell_cross_sell_agent,
                "prompter": self.upsell_prompter,
                "outreach": self.proactive_outreach_engagement_agent,
            },
            "retention": {
                "followup": self.follow_up_agent,
                "loyalty": self.customer_loyalty_agent,
            }
        }

    def handle_query(self, query):
        query_lower = query.lower()
        matched_agents = []

        for category, agents_dict in self.agents.items():
            for keyword, agent_func in agents_dict.items():
                if keyword in query_lower:
                    matched_agents.append((keyword, agent_func))

        if matched_agents:
            responses = []
            for keyword, agent in matched_agents:
                response = agent(query)
                responses.append(f"**{keyword.capitalize()} Agent:** {response}")
            return "\n\n".join(responses)

        # Fallback: call product discovery agent or give generic reply
        fallback_response = self.product_discovery_ai(query)
        if fallback_response != "No products matched your search.":
            return f"**Product Discovery Agent:** {fallback_response}"

        return "Sorry, I couldn't find an answer to your query. Please try rephrasing."


    def product_discovery_ai(self, data):
        products = {
            "Blue Casual Shirt": 29.99,
            "Red Formal Dress": 59.99,
            "Black Running Shoes": 89.99,
            "Green Summer Hat": 19.99,
            "White Cotton T-Shirt": 15.99,
            "Leather Wallet": 49.99,
        }
        matched = []
        for product_name, price in products.items():
            if any(word.lower() in product_name.lower() for word in data.split()):
                matched.append(f"{product_name} (${price:.2f})")

        if matched:
            return "Here are the products we found: " + ", ".join(matched)
        else:
            return "No products matched your search."

    def discount_adviser_agent(self, data):
        discounts = {
            "summer": "Summer Sale: 20% off on all summer clothing!",
            "winter": "Winter Offer: Buy 1 Get 1 Free on jackets!",
            "clearance": "Clearance Sale: Up to 50% off on selected items.",
        }
        for key, message in discounts.items():
            if key in data.lower():
                return message
        return "There are currently no special discounts available."

    def profile_matcher_agent(self, data):
        profiles = {
            "student": "Recommended budget-friendly products for students.",
            "professional": "Recommended premium wear for professionals.",
            "athlete": "Recommended sports and fitness products.",
        }
        for key, message in profiles.items():
            if key in data.lower():
                return message
        return "No specific profile match found."

    def segment_recommendations(self, data):
        segments = {
            "youth": "Trending fashion recommendations for the youth segment.",
            "senior": "Comfort and style recommendations for seniors.",
            "kids": "Fun and colorful clothing for kids.",
        }
        for key, message in segments.items():
            if key in data.lower():
                return message
        return "No segment-specific recommendations available."

    def upsell_cross_sell_agent(self, data):
        return "Based on your interest, we suggest adding matching accessories to your cart."

    def upsell_prompter(self, data):
        return "Don't miss out! Check our special offers for upgrades."

    def proactive_outreach_engagement_agent(self, data):
        return "We will reach out to you with personalized offers soon."

    def follow_up_agent(self, data):
        return "Thank you for your purchase! We will follow up with feedback requests."

    def customer_loyalty_agent(self, data):
        loyalty_status = {
            "iqra": "Gold member: You have 1500 loyalty points redeemable for discounts.",
            "guest": "Join our loyalty program today to start earning points!",
        }
        for key, msg in loyalty_status.items():
            if key in data.lower():
                return msg
        return "No loyalty information found for your profile."

def main():
    st.title("Sales Agents")
    st.write("Type your query below")

    orchestrator = SalesAgentsOrchestrator()

    user_query = st.text_input("Enter your query:")

    if st.button("Submit Query"):
        if not user_query.strip():
            st.warning("Query cannot be empty!")
        else:
            response = orchestrator.handle_query(user_query)
            st.markdown(response)  
if __name__ == "__main__":
    main()
