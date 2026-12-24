from collections import Counter
import string

def frequency_analysis(ciphertext):
    text_cleaned = ''.join(filter(str.isalpha, ciphertext)).upper()
    total_letters = len(text_cleaned)
    
    if total_letters == 0:
        return "No letters found to analyze."
        
    counts = Counter(text_cleaned)
    
    analysis = []
    for letter, count in counts.items():
        percentage = (count / total_letters) * 100
        analysis.append((letter, count, percentage))
        
    analysis.sort(key=lambda x: x[2], reverse=True)
    
    result_lines = ["\n--- Frequency Analysis Results ---"]
    result_lines.append(f"Total Letters Analyzed: {total_letters}\n")
    result_lines.append("Letter | Count | Percentage")
    result_lines.append("------ | ----- | ----------")
    
    for letter, count, percent in analysis:
        result_lines.append(f"  {letter}    | {count:<5} | {percent:6.2f}%")
            
    return "\n".join(result_lines)

print("### 5. Frequency Analysis ###")
ciphertext = input("Enter the ciphertext to analyze: ")
analysis_output = frequency_analysis(ciphertext)
print(analysis_output)
print("-" * 30)