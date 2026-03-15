import requests
import argparse
import sys
import concurrent.futures
from tabulate import tabulate

DEFAULT_API_KEY = "YOUR_API_KEY_HERE"

def get_services(api_key):
    return {
        # AI / ML
        "Gemini": f"https://generativelanguage.googleapis.com/v1beta/models?key={api_key}",
        "Vision API": f"https://vision.googleapis.com/v1/images:annotate?key={api_key}",
        "Speech-to-Text": f"https://speech.googleapis.com/v1/speech:recognize?key={api_key}",
        "Text-to-Speech": f"https://texttospeech.googleapis.com/v1/text:synthesize?key={api_key}",
        "Natural Language": f"https://language.googleapis.com/v1/documents:analyzeSentiment?key={api_key}",
        "Video Intelligence": f"https://videointelligence.googleapis.com/v1/videos:annotate?key={api_key}",
        "AutoML": f"https://automl.googleapis.com/v1/projects/test/locations?key={api_key}",
        "Recommendations AI": f"https://recommendationengine.googleapis.com/v1beta1/projects/test/catalogs?key={api_key}",

        # Maps Platform
        "Maps Geocoding": f"https://maps.googleapis.com/maps/api/geocode/json?address=London&key={api_key}",
        "Maps Directions": f"https://maps.googleapis.com/maps/api/directions/json?origin=Paris&destination=Berlin&key={api_key}",
        "Maps Distance Matrix": f"https://maps.googleapis.com/maps/api/distancematrix/json?origins=Paris&destinations=Berlin&key={api_key}",
        "Maps Elevation": f"https://maps.googleapis.com/maps/api/elevation/json?locations=39.7391536,-104.9847034&key={api_key}",
        "Maps Timezone": f"https://maps.googleapis.com/maps/api/timezone/json?location=39.7391536,-104.9847034&timestamp=1331161200&key={api_key}",
        "Maps Roads": f"https://roads.googleapis.com/v1/snapToRoads?path=60.170880,24.942795|60.170879,24.942796&key={api_key}",
        "Places API": f"https://maps.googleapis.com/maps/api/place/textsearch/json?query=restaurant&key={api_key}",
        "Places Nearby": f"https://maps.googleapis.com/maps/api/place/nearbysearch/json?location=48.8566,2.3522&radius=1500&key={api_key}",

        # Media
        "YouTube Data": f"https://www.googleapis.com/youtube/v3/search?part=snippet&q=test&key={api_key}",
        "YouTube Channels": f"https://www.googleapis.com/youtube/v3/channels?part=snippet&id=UC_x5XG1OV2P6uZZ5FSM9Ttw&key={api_key}",

        # Language
        "Translate": f"https://translation.googleapis.com/language/translate/v2?q=hello&target=es&key={api_key}",

        # Firebase
        "Firebase Dynamic Links": f"https://firebasedynamiclinks.googleapis.com/v1/shortLinks?key={api_key}",
        "Firebase Installations": f"https://firebaseinstallations.googleapis.com/v1/projects/test/installations?key={api_key}",
        "Firebase Remote Config": f"https://firebaseremoteconfig.googleapis.com/v1/projects/test/remoteConfig?key={api_key}",
        "Firebase App Check": f"https://firebaseappcheck.googleapis.com/v1/projects/test/apps?key={api_key}",
        "Firebase ML": f"https://firebaseml.googleapis.com/v1beta2/projects/test/models?key={api_key}",

        # Cloud Core
        "Cloud Storage": f"https://storage.googleapis.com/storage/v1/b?project=test&key={api_key}",
        "Cloud Functions": f"https://cloudfunctions.googleapis.com/v1/projects/test/locations?key={api_key}",
        "Cloud Run": f"https://run.googleapis.com/v1/projects/test/locations?key={api_key}",
        "Cloud Build": f"https://cloudbuild.googleapis.com/v1/projects/test/builds?key={api_key}",
        "Cloud Scheduler": f"https://cloudscheduler.googleapis.com/v1/projects/test/locations?key={api_key}",
        "Cloud Tasks": f"https://cloudtasks.googleapis.com/v2/projects/test/locations?key={api_key}",
        "Cloud Logging": f"https://logging.googleapis.com/v2/entries:list?key={api_key}",
        "Cloud Monitoring": f"https://monitoring.googleapis.com/v3/projects/test/metricDescriptors?key={api_key}",
        "Cloud PubSub": f"https://pubsub.googleapis.com/v1/projects/test/topics?key={api_key}",
        "Cloud IAM": f"https://iam.googleapis.com/v1/projects/test/serviceAccounts?key={api_key}",
        "Cloud Resource Manager": f"https://cloudresourcemanager.googleapis.com/v1/projects?key={api_key}",

        # Data & Analytics
        "BigQuery": f"https://bigquery.googleapis.com/bigquery/v2/projects?key={api_key}",
        "Bigtable": f"https://bigtableadmin.googleapis.com/v2/projects/test/instances?key={api_key}",
        "Datastore": f"https://datastore.googleapis.com/v1/projects/test:lookup?key={api_key}",
        "Firestore": f"https://firestore.googleapis.com/v1/projects/test/databases?key={api_key}",

        # AI Platform
        "Vertex AI": f"https://aiplatform.googleapis.com/v1/projects/test/locations?key={api_key}",

        # Enterprise APIs
        "Cloud Talent": f"https://jobs.googleapis.com/v4/projects/test/jobs?key={api_key}",
        "Cloud Healthcare": f"https://healthcare.googleapis.com/v1/projects/test/locations?key={api_key}",
        "Retail API": f"https://retail.googleapis.com/v2/projects/test/locations?key={api_key}",
        "Dialogflow": f"https://dialogflow.googleapis.com/v2/projects/test/agent?key={api_key}",
        "Document AI": f"https://documentai.googleapis.com/v1/projects/test/locations?key={api_key}",

        # Identity / Security
        "Identity Toolkit": f"https://identitytoolkit.googleapis.com/v1/accounts:signUp?key={api_key}",
        "Security Command Center": f"https://securitycenter.googleapis.com/v1/projects/test/sources?key={api_key}",

        # Networking
        "Service Networking": f"https://servicenetworking.googleapis.com/v1/services?key={api_key}",
        "DNS API": f"https://dns.googleapis.com/dns/v1/projects/test/managedZones?key={api_key}",

        # Misc
        "Calendar API": f"https://www.googleapis.com/calendar/v3/users/me/calendarList?key={api_key}",
        "Gmail API": f"https://gmail.googleapis.com/gmail/v1/users/me/profile?key={api_key}",
        "Drive API": f"https://www.googleapis.com/drive/v3/files?key={api_key}",
        "People API": f"https://people.googleapis.com/v1/people/me?key={api_key}",
        "Sheets API": f"https://sheets.googleapis.com/v4/spreadsheets?key={api_key}",
        "Docs API": f"https://docs.googleapis.com/v1/documents?key={api_key}",
        "Slides API": f"https://slides.googleapis.com/v1/presentations?key={api_key}"
    }

def check_service(service, url):
    try:
        r = requests.get(url, timeout=8)

        if r.status_code == 200:
            status = "Accessible"
            is_high_risk = any(keyword in service for keyword in ["Cloud", "Firebase", "Identity", "Security", "Big", "Data", "Vertex", "AutoML", "Storage"])
            severity = "High" if is_high_risk else "Medium"
        elif "API key not valid" in r.text or "API_KEY_INVALID" in r.text:
            status = "Invalid Key"
            severity = "Info"
        elif "not activated" in r.text or "API_NOT_ENABLED" in r.text:
            status = "API not enabled"
            severity = "Info"
        elif "REQUEST_DENIED" in r.text:
            status = "Denied / Restricted"
            severity = "Info"
        elif r.status_code == 403:
            status = "Forbidden"
            severity = "Info"
        else:
            status = f"HTTP {r.status_code}"
            severity = "Info"

    except Exception:
        status = "Connection Error"
        severity = "Info"

    return [service, status, severity]

def scan_key(api_key):
    services = get_services(api_key)
    results = []

    print(f"\n[*] Scanning API Key: {api_key[:10]}...{api_key[-5:] if len(api_key) > 15 else ''}")

    # Use ThreadPoolExecutor for concurrent requests to speed up scanning
    with concurrent.futures.ThreadPoolExecutor(max_workers=15) as executor:
        future_to_service = {executor.submit(check_service, service, url): service for service, url in services.items()}
        for future in concurrent.futures.as_completed(future_to_service):
            try:
                result = future.result()
                results.append(result)
            except Exception as exc:
                service = future_to_service[future]
                results.append([service, f"Error: {exc}", "Info"])

    affected_results = [r for r in results if r[1] == "Accessible"]
    total_scanned = len(results)
    impacted_count = len(affected_results)
    
    print(f"[*] Total Services Scanned: {total_scanned}")
    print(f"[*] Services Impacted:    {impacted_count}")
    
    if impacted_count > 0:
        overall_severity = "High" if any(r[2] == "High" for r in affected_results) else "Medium"
        print(f"[*] Overall Severity:     {overall_severity}")
        
        # Sort results by Service name for consistency
        affected_results.sort(key=lambda x: x[0])
        print("\n[!] Affected Services:")
        print(tabulate(affected_results, headers=["Service", "Access Status", "Severity"], tablefmt="grid"))
    else:
        print("[*] Overall Severity:     Low (No services exposed or valid)")

def main():
    parser = argparse.ArgumentParser(description="Google API Key Scanner")
    parser.add_argument("-k", "--key", help="Single Google API key to scan")
    parser.add_argument("-f", "--file", help="File containing a list of API keys (one per line)")
    
    args = parser.parse_args()
    
    # If no arguments are provided, use the hardcoded key so standard execution doesn't break
    if not args.key and not args.file:
        if DEFAULT_API_KEY and DEFAULT_API_KEY != "YOUR_API_KEY_HERE":
            print("[*] No arguments provided. Using the default hardcoded API key.")
            print("[*] Use -h or --help to see other options.")
            scan_key(DEFAULT_API_KEY)
        else:
            parser.print_help()
            sys.exit(1)
            
    if args.key:
        scan_key(args.key)
        
    if args.file:
        try:
            with open(args.file, 'r') as f:
                keys = [line.strip() for line in f if line.strip()]
            for key in keys:
                scan_key(key)
        except Exception as e:
            print(f"Error reading file {args.file}: {e}")

if __name__ == "__main__":
    main()