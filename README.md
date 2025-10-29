# 🧠 DRF Serializer Learning Project – Market API

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Django REST Framework](https://img.shields.io/badge/DRF-3.x-red.svg)
![Status](https://img.shields.io/badge/status-learning-green.svg)
![License](https://img.shields.io/badge/license-MIT-lightgrey.svg)

## 📘 Overview

This repository contains a **Django REST Framework** learning project that demonstrates different levels of **Serializer complexity**:

- ✅ Basic `ModelSerializer` usage  
- ✅ Custom validation (`validate_<field>`)  
- ✅ Nested and Hyperlinked Serializers  
- ✅ Serializer inheritance and dynamic fields  
- ✅ Manual (“hard way”) Serializers with explicit fields, `create()` and `update()` methods  
- ✅ Functional CRUD Views using `@api_view`  

The project models a simple marketplace with three entities:

- **Market** – represents a market with name, location, and net worth  
- **Seller** – connected to multiple markets (M2M relation)  
- **Product** – linked to one seller and one market (FK relations)

---

## 🧩 Project Structure

```
market_app/
│
├── models.py                 # Market, Seller, Product models
├── serializers.py            # Simple & Hyperlinked serializers
├── views.py                  # Functional CRUD views
├── urls.py                   # Endpoints and route names
└── ...
```

---

## 🧠 Learning Goals

This repository helps to **understand** not only *how* serializers work but also *why* they are structured this way.

| Concept | Description |
|----------|-------------|
| `ModelSerializer` | Generates fields automatically from the model. |
| `Serializer` (manual) | Explicitly defines every field, `create` and `update`. |
| `HyperlinkedRelatedField` | Displays relations via URLs instead of nested data. |
| `PrimaryKeyRelatedField` | Accepts IDs for writable fields (FK/M2M). |
| `SerializerMethodField` | Adds computed or derived data. |
| `validate_<field>` | Custom field-level validation logic. |
| `context={'request': request}` | Required for absolute URLs in hyperlinked serializers. |

---

## ⚙️ Installation & Setup

```bash
# 1️⃣ Clone this repo
git clone https://github.com/AbbasEl11/drf-market-serializer.git
cd drf-market-serializer

# 2️⃣ Create & activate a virtual environment
python -m venv venv
source venv/bin/activate  # (on Windows: venv\Scripts\activate)

# 3️⃣ Install dependencies
pip install -r requirements.txt

# 4️⃣ Run migrations & start server
python manage.py migrate
python manage.py runserver
```

---

## 🔗 API Endpoints

| Method | Endpoint | Description |
|---------|-----------|-------------|
| `GET` | `/market/` | List all markets (hyperlinked serializer, reduced fields) |
| `POST` | `/market/` | Create a new market |
| `GET` | `/market/<id>/` | Get full market details |
| `PUT` | `/market/<id>/` | Update market details |
| `DELETE` | `/market/<id>/` | Delete a market |
| `GET` | `/seller/` | List sellers (with linked markets) |
| `GET` | `/product/` | List products (with linked market & seller URLs) |

---

## 🧱 Example JSON Response (Product)

```json
{
  "id": 3,
  "name": "Organic Apples",
  "description": "Fresh from the valley",
  "price": "12.99",
  "market": "http://localhost:8000/market/1/",
  "seller": "http://localhost:8000/seller/2/"
}
```

---

## 🧮 Example Serializer Logic

**ProductSerializer** — reads related models as hyperlinks but writes via IDs:

```python
class ProductSerializer(serializers.ModelSerializer):
    market = serializers.HyperlinkedRelatedField(read_only=True, view_name="market-detail")
    market_id = serializers.PrimaryKeyRelatedField(queryset=Market.objects.all(), source='market')
    seller = serializers.HyperlinkedRelatedField(read_only=True, view_name="seller-detail")
    seller_id = serializers.PrimaryKeyRelatedField(queryset=Seller.objects.all(), source='seller')

    class Meta:
        model = Product
        fields = ["id", "name", "description", "price", "market_id", "seller_id", "seller", "market"]
```

---

## 🧩 “Hard Way” (Advanced Learning Path)

This project also includes **manual Serializers** for full control:

- Explicitly define all fields
- Write your own `create()` / `update()` logic
- Validate related objects by ID

Example:

```python
class SellersCreateSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=255)
    contact_info = serializers.CharField()
    markets = serializers.ListField(child=serializers.IntegerField(), write_only=True)

    def validate_markets(self, value):
        markets = Market.objects.filter(id__in=value)
        if len(markets) != len(value):
            raise serializers.ValidationError("Invalid market IDs.")
        return value

    def create(self, validated_data):
        market_ids = validated_data.pop("markets")
        seller = Seller.objects.create(**validated_data)
        markets = Market.objects.filter(id__in=market_ids)
        seller.markets.set(markets)
        return seller
```

---

## 🧰 Tech Stack

- **Python 3.10+**
- **Django 5.x**
- **Django REST Framework (DRF)**
- SQLite (default, easy setup)
- Postman (for testing)

---

## 📚 References

- [Django REST Framework Docs](https://www.django-rest-framework.org/)
- [Official Django Documentation](https://docs.djangoproject.com/en/stable/)
- [Your PDF: DRF_Serializer_LernDoku.pdf](./DRF_Serializer_LernDoku.pdf) – detailed learning guide

---

## 🏁 Next Steps

- Move from functional views → `GenericAPIView` / `ViewSets`
- Add pagination & filtering (`django-filter`)
- Integrate authentication (Token/JWT)
- Write unit tests with `pytest-django`
- Deploy to Render / Railway / Heroku

---

## 👨‍💻 Author

**AbbasEl11**  


---

> _“Understanding serializers means mastering how your data moves through the API – from validation to representation.”_
