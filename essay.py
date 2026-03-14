from hf import generate_response

def essay_detail():
    topic=input("Enter topic of the essay").strip()
    length=["300 words","900 words","1200 words"]
    essay_type=input("What type of essay you want, eg: arguementative,interrogative,pursasive")
    for i,l in enumerate(length,1):
        print(i,". ",l)
        try:
            idx=int(input("Enter 1,2,or 3")).strip()
            if 1<=idx<=len(length):
                x=length[idx-1]
            else:
                x="300 words"
        except ValueError:
            x="300 words"
        target_audience=input("Who is tthe audience eg: HighSchool, College, Elementary ")
        return{
            "topic":topic,"length":x,"target_audience":target_audience,"essay_type":essay_type
        }
    
def generate_essay_content(details):
    try:
        temp=float(input("Enter 0.1(structure) to 0.7(creative): "))
        if not(0.1<=temp<=0.7):
            raise ValueError
    except ValueError:
        print("invalid temp")
        temp=0.3
    
    intro_prompt=f"Write an introduction for{details["essay_type"]} essay about {details["topic"]} essay for {details["target_audience"]} and  essay length{details["length"]}"
    intro_r=generate_response(intro_prompt,temperature=temp,max_tokens=1024)
    body_prompt=f"Write an full body for{details["essay_type"]} essay about {details["topic"]} essay for {details["target_audience"]} and  essay length{details["length"]}"
    body_r=generate_response(body_prompt,temperature=temp,max_tokens=1024)
    conclu_prompt=f"Write an conclusion for{details["essay_type"]} essay about {details["topic"]} essay for {details["target_audience"]} and  essay length{details["length"]}"
    conclu_r=generate_response(conclu_prompt,temperature=temp,max_tokens=1024)

def feedback_reinfinement():
    rate_satisfactory=int(input("rate the essay from 1-5"))
    try:
        if not(1<=rate_satisfactory<=5):
            raise ValueError
    except ValueError:
        print("Invalid rating, using 3")
        rate_satisfactory=3
    if rate_satisfactory!=5:
        feedback=input("Enter feedback for essay")
        thanks=f"{feedback}, Thanks for the feedback"
        print(thanks)
    else:
        print("Thank you")

def main():
    choice=int(input("Enter 1 or 2."))
    details=essay_detail()
    if choice==1:
        generate_essay_content(details)
    else:
        feedback_reinfinement()

if __name__=="__main__":
    main()