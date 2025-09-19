def validate_price(price):
    try:
      price_float = float(price)
      return price_float >= 0
    except (ValueError, TypeError):
      return False


def validate_cost(cost):
    try:
      cost_float = float(cost)
      return cost_float >= 0
    except (ValueError, TypeError):
      return False

  
def validate_quantity(quantity):
    try:
      quantity_int = int(quantity)
      return quantity_int >= 0
    except (ValueError, TypeError):
      return False
  
def validate_string(input_str, min_length = 2):
    if isinstance(input_str, str) and len(input_str.strip()) >= min_length:
        return input_str
    else:
        return False
      
def validate_product(name, price, cost, quantity):
  errors = []
  if not name or len(name.strip()) < 2:
      errors.append("Le nom doit avoir au moins 2 caractères")
  if not validate_price(price):
      errors.append("Le prix de vente doit etre un nombre positif")
  if not validate_cost(cost):
      errors.append("Le prix d'achat doit etre un nombre positif")
  if not validate_quantity(quantity):
      errors.append("La quantité doit etre un entier positif")
      
  return errors      
      

def validate_supplier(name, email, phone):
  import re
  errors = []

  if not name or len(name.strip()) < 2:
    errors.append("Le nom doit avoir au moins 2 caractères")
  if email: 
    email_pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'
    if not re.match(email_pattern, email):
        errors.append("Le format de votre email est invalide. Ex d'un bon email : jean.dupont@exemple.com")
  if phone:
    numeros_only = re.sub(r'\D', '', str(phone))
    if not (8 <= len(numeros_only) <= 15):
        errors.append("Votre numéro de téléphone est invalide. Ex d'un bon numéro : 66000000")
      
  return errors  
      
def isIdExist(data, entity, id):
  entity_id_exist = False
  for entite in data[entity]:
      if id == entite['id']:
        entity_id_exist = True
        return True, entite
  if not entity_id_exist:
      return False
