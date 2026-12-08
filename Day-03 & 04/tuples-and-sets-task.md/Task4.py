# 4. Set differences between newsletter subscribers and purchasers
subscribers = {"riya@gmail.com", "aman@gmail.com", "sara@gmail.com", "kabir@gmail.com"}
purchasers = {"aman@gmail.com", "kabir@gmail.com", "zoya@gmail.com"}

never_purchased = subscribers.difference(purchasers)
never_subscribed = purchasers.difference(subscribers)
print("4. Subscribed but never purchased:", never_purchased)
print("   Purchased but never subscribed:", never_subscribed)