from typing import Dict

def get_suspicious_filenames():
    return [
        "Invoice_12345", "Payment_Confirmation", "Document_Important", "Your_Invoice", "Free_Software_Installer",
        "Update_Required", "Congratulations_Winner", "Resume_JohnDoe", "Photo_Album", "Bank_Statement",
        "Meeting_Agenda", "Discount_Coupon", "Security_Update", "Gift_Card_Claim", "Travel_Itinerary",
        "Job_Application", "Order_Confirmation", "New_Video_Message", "Account_Alert", "Friend_Request",
        "Final_Notice", "Tax_Return", "Shipping_Invoice", "Credit_Alert", "Password_Reset"
    ]


def get_suspicious_extensions():
    return [
        "exe", "scr", "bat", "cmd", "vbs", "js", "pif", "com", "hta", "wsf", "msi", "dll", "zip",
        "rar", "iso", "jar", "ps1", "sh", "cmd", "ade", "adp", "asx", "cpl", "msc", "wsc"
    ]



def is_suspicious(file_info: Dict[str, str]) -> bool:
    """
    Checks if a file is suspicious.
    :param file_info: Dictionary with file details
    :return: True if file is suspicious, False otherwise
    """
    return file_info["name"] in get_suspicious_filenames() or file_info["extension"] in get_suspicious_extensions()
