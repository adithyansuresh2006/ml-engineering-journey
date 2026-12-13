from functools import reduce

def main():
  raw_data = ["10", None, "20", "0", "30", None, "40"]
  labels = ["Cat", "Dog", "CAT", "Bird", "dog", "cat"]
  models = [
      ("CNN", 0.92),
      ("RNN", 0.78),
      ("Transformer", 0.96),
      ("MLP", 0.85)
  ]
  probabilities = [0.12, 0.85, 0.49, 0.91, 0.50]
  actual = [0, 1, 0, 1, 0]
  weights = [2, 3, 4, 5]

  valid_data = list(filter(None,raw_data))
  print(f"Valid data: {valid_data}")

  valid_int = list(map(int,valid_data))
  print(f"valid integer: {valid_int}")

  min_value, max_value = min(valid_int), max(valid_int)
  value_range = max_value-min_value
  normalized = [(x - min_value)/value_range for x in valid_int]
  print(f"normalized list: {normalized}")

  unique_labels = {name.lower() for name in labels}
  print(f"unique labels{unique_labels}")

  label_mapping = {key: x for x,key in enumerate(sorted(unique_labels))}
  print(f"label mapping: {label_mapping}")

  lower_labels = [label.lower() for label in labels]
  encode_labels = [label_mapping[x] for x in lower_labels]
  print(f"encoded labels: {encode_labels}")

  ranked = sorted(
    models,
    key = lambda x : x[1],
    reverse = True
  )
  print(f"ranked model: {ranked}")

  filtering = list(filter(lambda x: x[1] >=0.9, ranked))
  print(f"Model with atleast 90% accuracy: {filtering}")

  binary_predic = [1 if x >= 0.5 else 0 for x in probabilities ]
  print(f"Binary prediction: {binary_predic}")

  matches = [a == p for a,p in zip(actual,binary_predic)]
  accuracy = (sum(matches)/len(actual))*100
  print(f"classification accuracy: {accuracy}")

  pdt_weight = reduce(lambda a,b : a*b, weights)
  print(f"Product of weights: {pdt_weight}")
  
if __name__ == "__main__":
  main()