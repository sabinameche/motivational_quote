import random
from django.utils import timezone
def quote_of_the_day(request):
    quotes_list=['''"Don’t watch the clock; do what it does. Keep going." — Sam Levenson''',''' "Success is not final, failure is not fatal: It is the courage to continue that counts." — Winston Churchill''',''' "Success is not final, failure is not fatal: It is the courage to continue that counts." — Winston Churchill''',''' "The secret of getting ahead is getting started." — Mark Twain''',''' "Dream big. Start small. Act now." — Robin Sharma''',''' "It always seems impossible until it’s done." — Nelson Mandela''','''"Push yourself, because no one else is going to do it for you." ''',''' "Great things never come from comfort zones."''',''' "Believe you can and you’re halfway there." — Theodore Roosevelt''',''' "Don’t limit your challenges. Challenge your limits."''',''' "The harder you work for something, the greater you’ll feel when you achieve it."''','''"Do something today that your future self will thank you for." ''',''' "Discipline is doing what needs to be done, even if you don’t want to do it."''',''' "Success doesn’t come from what you do occasionally, it comes from what you do consistently."''','''"If you get tired, learn to rest, not to quit." — Banksy ''','''"The best view comes after the hardest climb." ''',''' "You don’t have to be great to start, but you have to start to be great." — Zig Ziglar''','''"Don’t be afraid to give up the good to go for the great." — John D. Rockefeller ''','''"Small progress is still progress." ''',''' "Your only limit is your mind."''','''"Start where you are. Use what you have. Do what you can." — Arthur Ashe ''']
    random_quote_of_the_day=random.choice(quotes_list)
    image_lists=[]
    return {'today_quote':random_quote_of_the_day}
def time_of_the_day(request):
    time_now=timezone.now()
    return {'time_right_now':time_now}





































