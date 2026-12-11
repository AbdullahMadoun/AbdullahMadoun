## Abdullah Madoun

I like finding out where the time goes in AI systems, then making it go brrr. Software engineering graduate from KFUPM (May 2026).

These days I'm working on the Ozaki scheme (FP64 matrix products on INT8 tensor cores): its libraries, formats and what it costs on NVIDIA, AMD and Intel hardware.

**Things I've worked on**

- [Ozaki-Implementations](https://github.com/AbdullahMadoun/Ozaki-Implementations): annotated CUDA re-implementations of the Ozaki scheme, following Yuki Uchino's ozIMMU_simple (credited in the repo). Scheme I (ozIMMU and its error-free variant): FP64-to-INT8 slicing, INT8 tensor-core GEMMs through cuBLAS, exponent reconstruction. Scheme II in progress.
- Open source: a cluster-counting fix in FlashInfer's masked grouped-GEMM scheduler ([![PR status](https://raw.githubusercontent.com/AbdullahMadoun/AbdullahMadoun/pr-status/flashinfer-ai_flashinfer_9697.svg) #9697](https://github.com/flashinfer-ai/flashinfer/pull/9697)), co-author of a Stream-K schedule for its SM120 FP8 GEMM ([![PR status](https://raw.githubusercontent.com/AbdullahMadoun/AbdullahMadoun/pr-status/flashinfer-ai_flashinfer_10174.svg) #10174](https://github.com/flashinfer-ai/flashinfer/pull/10174)), two SM120 blockwise-scaling fixes in CUTLASS, one a fence for a rare wrong result ([![PR status](https://raw.githubusercontent.com/AbdullahMadoun/AbdullahMadoun/pr-status/NVIDIA_cutlass_3964.svg) #3964](https://github.com/NVIDIA/cutlass/pull/3964), [![PR status](https://raw.githubusercontent.com/AbdullahMadoun/AbdullahMadoun/pr-status/NVIDIA_cutlass_3974.svg) #3974](https://github.com/NVIDIA/cutlass/pull/3974)), and an INT32-overflow fix in RIKEN's accelerator for ozIMMU when k is not a power of two ([![PR status](https://raw.githubusercontent.com/AbdullahMadoun/AbdullahMadoun/pr-status/RIKEN-RCCS_accelerator_for_ozIMMU_2.svg) #2](https://github.com/RIKEN-RCCS/accelerator_for_ozIMMU/pull/2)). 
- [gpu-systems](https://github.com/AbdullahMadoun/gpu-systems): CUDA kernels by hand (sum reduction, RMSNorm, softmax, embedding fused with LayerNorm), FlashAttention-2 forward in PyTorch and Triton, fused Triton softmax and RMSNorm (3.8× and 2.3× faster than naive PyTorch), and tiled CUDA matmul.
- [transformer-foundations](https://github.com/AbdullahMadoun/transformer-foundations): a decoder-only language model and BPE tokenizer in plain PyTorch, with my own attention, RMSNorm and AdamW (Stanford CS336, Assignment 1).
- [paper-implementations](https://github.com/AbdullahMadoun/paper-implementations): eight papers, from the sparsely-gated mixture-of-experts layer to sparse autoencoders and a multi-GPU Transformer.
- [visor](https://github.com/AbdullahMadoun/visor): browser automation that reads the screen with OCR, clicks what it sees, and remembers its fixes.

**Away from the keyboard:** chess (Lichess 2256, Saudi universities champion) and night-sky photography ([@astroaboud](https://www.instagram.com/astroaboud/)).

[LinkedIn](https://www.linkedin.com/in/abdullah-madoun/) · [Email](mailto:abdullah.h.madoun@gmail.com)
