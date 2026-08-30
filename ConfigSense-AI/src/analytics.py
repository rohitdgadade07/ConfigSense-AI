def review_metrics(reviews):
    total = len(reviews)
    if total == 0:
        return {"total": 0, "accepted": 0, "edited": 0, "rejected": 0, "agreement": None}
    accepted = sum(r["decision"] == "Accept" for r in reviews)
    edited = sum(r["decision"] == "Edit" for r in reviews)
    rejected = sum(r["decision"] == "Reject" for r in reviews)
    return {
        "total": total,
        "accepted": accepted,
        "edited": edited,
        "rejected": rejected,
        "agreement": round(accepted / total * 100, 1),
    }
