# GlobalLogistics Corp: Multi-Cloud and Hybrid Architecture Proposal

**Course:** NUS DevOps - Module 16  
**Assignment:** Required Assignment 16.2  
**Date:** 2026-08-02

## Architecture Diagram (Mapped to the 3 Workload Requirements)

![alt text](image.png)

**Figure 1:** Architecture mapped directly to Task 1 (Route Optimization), Task 2 (Tracking Portal), and Task 3 (Payroll and Accounting).

---

## Task 1: Cloud Delivery and Deployment Model Architecture

### Workload 1: Core proprietary route-optimisation algorithm (Python, custom kernel, GPU tuning)
- **Recommended Delivery Model:** IaaS
- **Recommended Deployment Model:** Hybrid Cloud
- **Justification:**
  - This workload requires low-level operating system access for custom kernel modifications and specialized GPU tuning.
  - IaaS is the best fit because it provides direct VM/OS control.
  - Hybrid deployment supports a controlled private primary environment while enabling burst capacity in public cloud GPU infrastructure during demand spikes.

### Workload 2: Customer-facing tracking portal (instant global scale + AI predictions)
- **Recommended Delivery Model:** PaaS (plus managed AI services)
- **Recommended Deployment Model:** Multi-Cloud (Public)
- **Justification:**
  - PaaS supports rapid autoscaling, global rollout, and reduced operational overhead.
  - Managed AI services accelerate implementation of delivery-time prediction features.
  - Multi-cloud public deployment improves performance reach and reduces reliance on a single provider.

### Workload 3: Internal payroll and accounting platform (sensitive records + data residency laws)
- **Recommended Delivery Model:** PaaS for application/runtime + managed regional database services
- **Recommended Deployment Model:** Hybrid Cloud
- **Justification:**
  - Highly sensitive financial records require strong governance and strict access controls.
  - Data-residency laws require storage and processing in specific local jurisdictions.
  - Hybrid architecture keeps critical controls in private/compliant zones while using approved regional managed services where permitted.

### Task 1 Summary Table

| Workload | Delivery Model | Deployment Model | Why This Fits the Constraint |
|---|---|---|---|
| Route optimization algorithm | IaaS | Hybrid | Needs custom OS kernel access and GPU hardware tuning |
| Tracking portal + AI | PaaS + Managed AI | Multi-Cloud Public | Needs instant worldwide scale, analytics services, and cloud diversity |
| Payroll and accounting | PaaS + Regional Managed DB | Hybrid | Needs strict data-residency compliance and financial data protection |

---

## Task 2: Resilience and Multi-Cloud Strategy

### How the design ensures resiliency
- Tracking portal runs active-active across two public cloud providers.
- Each provider uses multiple regions.
- Global DNS/GSLB health checks automatically route traffic to healthy endpoints.
- Stateless app services and shared data integration improve continuity and recovery.
- Cross-cloud replication/event streaming supports data availability and recovery consistency.

### Outage mechanism for massive regional data-center failure
If one major provider region fails:
1. Health checks mark the failing endpoint as unhealthy.
2. DNS/GSLB removes impacted endpoint(s) from routing.
3. Traffic is redirected to unaffected regions and the second cloud provider.
4. Portal stays available while failed components recover.
5. Event-driven synchronization reconciles any delayed processing.

### How vendor lock-in is reduced
- Containerized services improve portability across clouds.
- Infrastructure as Code modules are structured per provider but standardized in design.
- Open observability and CI/CD patterns reduce dependence on proprietary tooling.
- AI integration is abstracted through a gateway pattern to support multiple providers.

---

## Task 3: Shared Responsibility Matrix

| Responsibility Area | Cloud Provider | GlobalLogistics Corp | Explanation |
|---|---|---|---|
| Physical security and cooling of server racks | Yes | No | Provider owns and operates physical data-center infrastructure |
| Patching guest operating system of route-optimisation IaaS servers | No | Yes | Customer controls guest OS due to custom kernel requirements |
| Managing runtime dependencies and platform frameworks on tracking portal (PaaS) | Mostly Yes | Partial | Provider manages platform runtime, customer governs app-level dependencies |
| Application-level data encryption | Partial (tools/services) | Yes | Customer defines encryption implementation and policy |
| IAM roles, permissions, least-privilege policy | Partial (IAM platform) | Yes | Customer defines and enforces access controls |

### Responsibility Boundary Interpretation
- In **IaaS**, customer responsibility is higher (OS, middleware, app, and data controls).
- In **PaaS**, provider manages more platform layers, while customer remains responsible for application security, data governance, and IAM policy correctness.

---

## Task 4: Future-Proofing with DevOps and Serverless

### Infrastructure as Code (IaC) strategy
- Use Terraform or OpenTofu to define networks, IAM, compute, databases, and observability.
- Use reusable modules to standardize multi-cloud and hybrid deployments.
- Add policy-as-code checks for encryption, residency, and tagging compliance.
- Integrate plan/apply pipelines with reviews and drift detection.

### Serverless strategy
- Adopt event-driven functions for asynchronous and bursty tasks such as:
  - Shipment status notifications
  - Data enrichment and lightweight AI inference triggers
  - Integration hooks and scheduled processing
- Benefits:
  - Pay-per-use cost efficiency
  - Faster microservice delivery
  - Reduced operational burden for non-core workloads

### Expected outcomes
- Faster environment provisioning and release cycles
- Improved scalability and resilience
- Better governance consistency across clouds
- Lower total operational overhead

---

## Conclusion

The proposed architecture matches each workload to the most suitable delivery and deployment model based on technical and regulatory constraints. It combines hybrid and multi-cloud patterns to achieve resilience, compliance, and cost-aware scalability while clearly defining shared responsibility boundaries. The DevOps roadmap using IaC and serverless prepares GlobalLogistics for faster, safer, and more flexible future service delivery.
