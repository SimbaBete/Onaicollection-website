sculptures = [
{
   "name": "Be Mine",
   "price": 750
},
{
    "name": "Interlocking Forms I",
    "price": 500
},
{
    "name": "Winged Form V",
    "price": 175
}
]
print(f"Total sculptures: {len(sculptures)}")
for sculpture in sculptures:   
    if sculpture["price"] > 400:
        print(f'{sculpture["name"]} - ${sculpture["price"]}')
