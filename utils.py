def convert_user_input_to_int(content: str, error_message: str = "Không hợp lệ. Vui lòng nhập lại") -> int:
    """_summary_

    Args:
        content (str): _description_

    Returns:
        int: _description_
    """    
    
    while True:
        try:
            user_input = int(input(f"{content}: "))

        except ValueError:
            print(f"{error_message}")
            
        else:
            return user_input