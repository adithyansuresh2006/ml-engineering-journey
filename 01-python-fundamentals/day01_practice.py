def unique(data):
  uniq = set(data)
  return len(uniq)
  
def main():
  
  names = ["  ADITHYAN ", "Rahul", " ARJUN ", "rahul", "Vishnu"]
  actual = [80, 65, 90, 65, 50]
  predicted = [78, 70, 85, 68, 55]

  performance ={
    "excellent":0,
    "good":0,
    "average":0,
    "fail":0,
  }
  
  print("===== STUDENT PERFORMANCE ANALYZER =====")

  cleaned_list = [name.lower().strip() for name in names]
  print(f"cleaned list: {cleaned_list}")
  print()
  
  number_unique= len(set(cleaned_list))
  print(f"unique names: {number_unique}")
  print()
  
  student_marks = dict(zip(cleaned_list,actual))
  print(student_marks)
  print()
  
  for marks in actual:
    if marks >= 80:
      performance["excellent"] += 1
    elif marks >= 60:
      performance["good"] += 1
    elif marks >= 40:
      performance["average"] += 1
    else:
      performance["fail"] += 1

  print(performance)
  print()
  
  total_marks = sum(actual)
  mean_marks = total_marks / len(actual)
  stats_summary = (min(actual), max(actual), mean_marks)
  variance = sum((x - mean_marks) ** 2 for x in actual) / len(actual)
  print(f"Total marks: {total_marks}")
  print(f"Stats (min, max, mean): {stats_summary}")
  print(f"Population variance: {variance}")
  print()

  abs_errors = []
  sq_errors = []
  for a, p in zip(actual, predicted):
    abs_errors.append(abs(a - p))
    sq_errors.append((a - p) ** 2)

  mae = sum(abs_errors) / len(actual)
  mse = sum(sq_errors) / len(actual)
  print(f"Absolute errors: {abs_errors}")
  print(f"Squared errors: {sq_errors}")
  print(f"MAE: {mae}")
  print(f"MSE: {mse}")

if __name__ == "__main__":
  main()