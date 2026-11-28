# Required Assignment 15.2: Exploring and Using CDNs

Student: Muralee Krishnan  
Date: 2026-07-25  
Course Module: Module 15

## 1) CNN CDN Evidence

### Screenshot: CNN Image URL Demonstrating CDN Usage

![CNN image URL demonstrating CDN usage](../my-cdn-test/CNN%20image%20url.png)

### Brief Explanation 
The screenshot shows CNN serving an image from a media subdomain URL path (media.cnn.com/api/v1/images/...). This is a common CDN pattern where static assets such as images are delivered from a specialized delivery endpoint rather than the main application host. It allows CNN to distribute media from edge locations closer to users, reducing latency and improving load time during traffic spikes.

## 2) Static Site Deployment with Surge

### Screenshot: Successful Surge Deployment Output

![Successful Surge deployment output](../my-cdn-test/surge%20website%20deployment%20process.png)

### Deployment Observation
The terminal output confirms a successful publish to lethal-lake.surge.sh and shows CDN propagation at 100%. It also lists multiple global edge points (for example: San Francisco, London, Toronto, New York, Amsterdam, Frankfurt, Singapore, Bangalore, Sydney, and Tokyo), which demonstrates global CDN distribution.

### Screenshot: Deployed Website

![Deployed website on Surge](../my-cdn-test/surge%20website%20deployment.png)

### Website Verification Observation
The browser screenshot confirms that the site is publicly accessible at lethal-lake.surge.sh and renders the expected page content: Hello from the CDN!. This verifies that deployment and public content delivery through Surge CDN are functioning correctly.

## 3) CDN Concepts Explained

### CDN Offloading
CDN offloading means static files (HTML, CSS, JavaScript, images, and media) are served by edge infrastructure instead of only by the origin server. This reduces origin workload, lowers hosting pressure, and improves reliability under high traffic.

### Global Distribution
Global distribution means copies of content are available in many regions worldwide. Users are served from a geographically closer edge node, which reduces round-trip time and improves page responsiveness.

### Caching
Caching stores frequently requested files at edge locations so repeated requests do not need to travel back to origin each time. This decreases latency for users, reduces bandwidth consumed at origin, and helps maintain stable performance during peak demand.

## 4) Final Reflection (150-200 words)

CDNs are a practical example of distributed systems working at internet scale. In this exercise, CNN media delivery and the Surge deployment both showed how static content can be pushed to globally distributed edge locations instead of being served only from a single origin. This architecture improves performance because users fetch files from nearby nodes, reducing network distance and latency. It also improves scalability, since edge servers absorb a large percentage of requests and prevent the origin from becoming a bottleneck during traffic bursts.

From a reliability perspective, CDNs increase fault tolerance by providing multiple delivery paths across regions. If one edge location is degraded, traffic can be routed through other healthy points of presence. Caching further strengthens this model by keeping frequently requested assets at the edge, resulting in faster repeat access and lower origin dependency. For user experience, these technical advantages translate directly into quicker page loads, smoother media rendering, and more consistent behavior under load. Overall, CDNs are not just performance add-ons; they are core infrastructure components for building resilient, high-scale, user-friendly web systems.

## 5) Screenshot Checklist Included

- CNN image URL screenshot showing CDN/media path
- Successful Surge deployment terminal output screenshot
- Live deployed site screenshot
