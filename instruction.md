You are given an Apache-style access log at:



/app/access.log



Create a JSON report at:



/app/report.json



The JSON object must contain exactly these fields:



\- total\_requests: total number of non-empty log lines in the access log.

\- unique\_ips: number of unique client IP addresses.

\- top\_path: the request path that appears most frequently in the access log.



Example format:



{

&nbsp; "total\_requests": 123,

&nbsp; "unique\_ips": 17,

&nbsp; "top\_path": "/index.html"

}



Success Criteria



1\. /app/report.json exists.

2\. /app/report.json contains valid JSON.

3\. The JSON object contains exactly these keys:

&nbsp;  - total\_requests

&nbsp;  - unique\_ips

&nbsp;  - top\_path

4\. The values are correctly computed from /app/access.log.

