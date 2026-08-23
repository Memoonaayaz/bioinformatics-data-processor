import json

def write_json_report(results, output_path):
    with open(output_path , 'w') as f:
        json.dump(results , f , indent=4)
        
def write_text_summary(results, output_path):
    success_count = 0
    partial_count = 0
    failed_count = 0
    for result in results:
        if result['status'] == 'success':
            success_count +=1
        elif result['status'] == 'partial':
            partial_count +=1
        else:
            failed_count +=1
    with open(output_path, 'w') as f:
        f.write(f"total genes processed: {len(results)} \n")
        f.write(f'success {success_count} \n')
        f.write(f'partial {partial_count} \n')
        f.write(f'failed {failed_count}')
        