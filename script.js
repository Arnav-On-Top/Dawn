let wallpaper=document.getElementById("wallpaper");
let message=document.getElementById("message");
let seedText=document.getElementById("seed");
let generateButton=document.getElementById("generateButton");
let downloadButton=document.getElementById("downloadButton");
let imageURL=null;
generateButton.addEventListener("click", async function(){
    generateButton.disabled=true;
    downloadButton.disabled=true;
    message.textContent="Creating...";
    try{
        let response=await fetch("/generate",{
            method:"POST"
        });
        if(!response.ok){
            throw new Error("Wallpaper generation failed");
        }
        let blob=await response.blob();
        if(imageURL){
            URL.revokeObjectURL(imageURL);
        }
        imageURL=URL.createObjectURL(blob);
        wallpaper.src=imageURL;
        let seed=response.headers.get("X-Seed");
        seedText.textContent="Seed: "+seed;
        message.textContent="Wallpaper ready";
        downloadButton.disabled=false;
    } catch(error){
        message.textContent="Something went wrong";
        console.log(error);
    }
    generateButton.disabled=false;
});
downloadButton.addEventListener("click", function(){
    if(!imageURL){
        return;
    }
    let link=document.createElement("a");
    link.href=imageURL;
    link.download="DawnWallpaper.png";
    link.click();
});